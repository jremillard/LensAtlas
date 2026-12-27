"""US9531942B2/example-3: camera lens, 11 elements, 56.98 mm, f/1.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 56.98 / 1.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (163.41, 2.59, (1.48749, 70.2)),  # 1
    (1252.6, 0.15, None),
    (32.582, 9.16, (1.497, 81.6)),
    (177.38, 0.15, None),
    (31.661, 4.54, (1.497, 81.6)),  # 5
    (55.403, 0.4, None),
    (28.432, 3.99, (1.883, 40.8)),
    (51.536, 1.3, (1.75211, 25.1)),
    (28.992, 2.96, None),
    (89.503, 1.21, (1.673, 38.2)),  # 10
    (15.974, 6.22, None),
    (0.0, 11.59, None),  # 12: stop
    (-187.802, 1.5, (1.58313, 59.4)),
    (74.266, 0.39, None),
    (-193.91, 6.96, (1.883, 40.8)),  # 15
    (-13.865, 1.21, (1.6668, 33)),
    (29.688, 6.63, (1.883, 40.8)),
    (-55.427, 0.9, None),
    (289.87, 1.81, (1.48749, 70.2)),
    (-289.87, 10.0, None),  # 20
    (0.0, 2.8, (1.5168, 64.2)),
    (0.0, 4.685894, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    13: (-1.0, 3.8393566e-04, -6.2592552e-04, 1.477835e-04, -1.4352983e-05, -4.3588543e-06, 1.1550101e-06, -8.1701706e-09, -2.0799721e-08, 1.8896154e-09, -7.7228059e-11, -3.5277023e-12, 5.6690635e-12, -7.1519452e-13, -3.4765348e-14, 9.49641e-15, -1.8369342e-16, -3.5656606e-17, 1.5813241e-18),
    14: (-1.0, 3.2574414e-04, -5.1485989e-04, 1.1258987e-04, -1.045219e-05, -3.6580954e-06, 1.2413561e-06, -8.9862297e-08, -1.9808269e-08, 4.6427534e-09, -2.0450812e-10, -4.804073e-11, 6.9487622e-12, -5.5600157e-14, -5.2312313e-14, 3.3641818e-15, 6.5265695e-17, -1.2833819e-17, 3.4385862e-19),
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
