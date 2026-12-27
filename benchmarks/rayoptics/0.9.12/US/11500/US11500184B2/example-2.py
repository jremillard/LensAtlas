"""US11500184B2/example-2: camera lens, 11 elements, 34.989 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 34.989 / 1.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (100.0, 1.5, (1.48749, 70.24)),  # 1
    (28.63, 16.1, None),
    (25.51, 5.53, (1.883, 40.8)),
    (452.6, 0.2, None),
    (33.81, 5.58, (1.497, 81.61)),  # 5
    (-56.92, 1.35, (1.69895, 30.13)),
    (13.94, 0.37, None),
    (14.99, 2.92, (1.91082, 35.25)),
    (23.8, 3.42, None),
    (0.0, 8.17, None),  # 10: stop
    (-12.53, 1.3, (1.51633, 64.06)),
    (-20.85, 0.2, None),
    (-50.14, 4.51, (1.497, 81.61)),
    (-11.13, 1.3, (1.59551, 39.24)),
    (-24.85, 0.2, None),  # 15
    (96.7, 1.3, (1.85896, 22.73)),
    (31.98, 6.33, (1.883, 40.76)),
    (-25.58, 4.57, None),
    (-34.58, 1.35, (1.48749, 70.24)),
    (83.33, 10.0, None),  # 20
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 1.069, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    11: (-0.9, -5.25501e-04, 9.502263e-04, -4.7739023e-04, 9.4362708e-05, 2.5590244e-05, -1.5113692e-05, 1.9361473e-06, 1.1497364e-07, -8.4504542e-09, -1.31569e-08, 2.6124503e-09, -2.6930153e-10, 5.2623568e-11, -9.3872515e-12, 6.1024759e-13, 2.6516786e-14, -5.1069737e-15, 1.7710155e-16),
    12: (-0.9, -2.9084148e-04, 6.8918858e-04, -4.0476077e-04, 2.217865e-04, -7.1826126e-05, 7.0734762e-06, 4.9660214e-06, -2.7827653e-06, 7.6816219e-07, -1.4786756e-07, 2.4223614e-08, -3.7505651e-09, 5.0165999e-10, -4.9244131e-11, 3.077224e-12, -9.9066089e-14, 4.5997054e-16, 4.0855602e-17),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
    sm.add_surface([radius, thickness, *(glass or ())])
    if number == STOP:
        sm.set_stop()
    if number in ASPHERES:
        conic, *terms = ASPHERES[number]
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
