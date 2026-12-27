"""US10564405B2/embodiment-2: camera lens, 8 elements, 0.95 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.95 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.715, 2.0, (1.835, 42.72)),  # 1
    (7.155, 2.38, None),
    (11.053, 0.8, (1.773, 49.62)),
    (3.886, 2.05, None),
    (35.342, 0.6, (1.74, 59.1)),  # 5
    (2.7, 1.98, None),
    (-4.1, 1.63, (1.697, 55.46)),
    (-45.0, 0.33, None),
    (3.949, 2.25, (1.805, 40.9)),
    (-9.538, 0.87, None),  # 10
    (0.0, 0.8, None),  # 11: stop
    (2.6, 2.02, (1.497, 81.61)),
    (-2.6, 0.3, (1.923, 20.88)),
    (5.023, 0.16, None),
    (4.213, 1.46, (1.74, 59.1)),  # 15
    (-2.86, 0.71, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.3, None),
    (0.0, 0.5, (1.517, 64.2)),
    (0.0, 0.53, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 4.892892e-03, -2.158396e-04, -9.654502e-06, 7.01999e-07),
    6: (-1.0, 4.137913e-03, 1.999401e-03, -1.680804e-04, 1.46057e-05),
    9: (0.0, -1.675004e-03, 4.028469e-04, -2.526123e-06, 0.0),
    10: (0.0, 3.439272e-03, 5.624994e-04, 1.25007e-06, 0.0),
    15: (0.0, -6.35044e-03, 1.350301e-03, 2.333793e-05, 0.0),
    16: (0.0, 2.009844e-02, -3.926191e-04, 5.144062e-04, 0.0),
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
print(json.dumps(out))
