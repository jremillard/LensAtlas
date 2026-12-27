"""US11137584B2/example-2: camera lens, 11 elements, 16.39 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 16.39 / 2.85

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (29.306, 1.0, (1.53172, 48.84)),  # 1
    (9.32, 5.08, None),
    (18.018, 1.99, (1.4139, 100.82)),
    (13.394, 5.64, None),
    (21.065, 1.79, (1.717, 47.93)),  # 5
    (59.758, 2.49, None),
    (0.0, 1.87, None),  # 7: stop
    (28.604, 2.57, (2.00069, 25.46)),
    (-14.499, 0.88, (1.72047, 34.71)),
    (31.075, 0.73, None),  # 10
    (-42.495, 2.04, (1.58313, 59.38)),
    (-13.722, 0.21, None),
    (-12.324, 0.87, (1.80518, 25.42)),
    (16.921, 5.77, (1.6516, 58.55)),
    (-12.943, 3.16, None),  # 15
    (179.998, 0.99, (1.816, 46.62)),
    (80.003, 3.35, (1.741, 52.64)),
    (-29.922, 4.02, None),
    (-22.44, 1.59, (1.80518, 25.42)),
    (-55.821, 11.32, None),  # 20
    (0.0, 2.85, (1.51633, 64.14)),
    (0.0, 1.09, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 1.220227e-04, -1.4706841e-07, 1.5829965e-08, 1.3458109e-11),
    4: (0.0, 8.1987425e-05, -1.1351536e-06, 4.0398201e-08, -3.9379522e-10),
    11: (0.0, -5.9910307e-05, -2.7105663e-06, 1.4008559e-07, -2.4029773e-09),
    12: (0.0, 7.1685548e-05, -1.8161585e-06, 8.7357737e-08, -1.3148164e-09),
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
        sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, *terms],  # starts with r^2
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 20, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[19:-1])
)
print(json.dumps(out))
