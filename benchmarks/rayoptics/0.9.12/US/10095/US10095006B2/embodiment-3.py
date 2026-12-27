"""US10095006B2/embodiment-3: camera lens, 5 elements, 18.297 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 18.297 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -2.978, None),  # 1: stop
    (6.554371668, 4.412, (1.565, 58)),
    (-211.7152777, 0.066, None),
    (9.98718216, 1.281, (1.565, 58)),
    (23.12125722, 0.598, None),  # 5
    (38.95570799, 0.69, (1.661, 20.4)),
    (4.810621404, 5.064, None),
    (103.702764, 2.166, (1.661, 20.4)),
    (-8.013104081, 0.264, None),
    (-5.015717295, 0.845, (1.565, 58)),  # 10
    (-21.11991266, 0.1, None),
    (0.0, 0.2, (1.517, 23.89)),
    (0.0, 2.317, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.1348746, -5.776488e-05, -1.320587e-06, -1.691e-08, -1.152064e-09),
    3: (-50.0, 7.217935e-05, 2.866757e-07, 1.310354e-07, -2.40686e-09),
    4: (3.250702, -1.961148e-04, -1.201508e-05, -4.841686e-07, 3.810963e-08),
    5: (2.816764, 1.177479e-03, -9.835966e-05, 2.827975e-06, 5.896078e-08),
    6: (-21.39729, -4.370928e-04, -2.942609e-05, 3.928295e-06, -1.082415e-07),
    7: (0.6669044, -2.066273e-03, 4.108396e-05, 1.820178e-06, -2.003579e-07),
    8: (50.0, -1.510328e-03, -1.359968e-04, 5.685535e-06, -4.530401e-07),
    9: (0.0568708, -1.898175e-04, -1.393332e-04, -6.751e-07, 9.779517e-08),
    10: (-2.49489, -5.518352e-04, -6.669906e-05, -4.023061e-06, 1.984131e-07),
    11: (4.940616, -9.989111e-04, -9.25776e-07, -1.037336e-06, -3.567327e-09),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
