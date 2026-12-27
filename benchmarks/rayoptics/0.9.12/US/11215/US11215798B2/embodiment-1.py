"""US11215798B2/embodiment-1: miniature camera lens, 6 elements, 3.89 mm, f/2.24. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 400.0
STOP = 1
EPD = 3.89 / 2.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.035, 0.941, (1.542, 62.9)),
    (-5.46, 0.064, None),
    (0.0, -0.016, None),
    (-7.238, 0.197, (1.614, 26)),  # 5
    (-202.84, 0.213, None),
    (3.038, 0.188, (1.686, 18.4)),
    (2.06, 0.363, None),
    (-3.631, 0.416, (1.686, 18.4)),
    (-3.059, 0.097, None),  # 10
    (2.066, 0.392, (1.534, 55.9)),
    (3.344, 0.391, None),
    (3.216, 0.35, (1.534, 55.9)),
    (1.277, 0.4, None),
    (0.0, 0.145, (1.517, 64.2)),  # 15
    (0.0, 0.518, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-7.541, 4.3445e-02, 1.021e-01, -7.8447e-01, 1.8427e+00, -2.4179e+00, 1.6256e+00, -4.3458e-01, 0.0, 0.0),
    3: (-48.108, -1.3443e-01, -2.4175e-01, 1.0121e+00, -2.1213e+00, 2.6494e+00, -1.7956e+00, 5.0823e-01, 0.0, 0.0),
    5: (47.991, 1.8755e-01, -6.0783e-02, 5.7304e-02, -2.0467e-01, 3.6712e-01, -1.3743e-01, 0.0, 0.0, 0.0),
    6: (90.0, 1.5773e-01, 3.387e-01, -9.3596e-01, 1.237e+00, -1.058e+00, 4.8305e-01, 0.0, 0.0, 0.0),
    7: (-1.6785, -3.8084e-01, 1.0763e-01, 8.7786e-01, -1.7544e+00, 1.4464e+00, -4.9057e-01, 0.0, 0.0, 0.0),
    8: (-1.6055, -2.7819e-01, -3.0521e-02, 6.9261e-01, -1.0392e+00, 7.0308e-01, -1.8642e-01, 1.9989e-03, 0.0, 0.0),
    9: (1.3177, 3.874e-01, -7.3061e-01, 9.1121e-01, -7.7023e-01, 3.6939e-01, -9.2374e-02, 9.0101e-03, 0.0, 0.0),
    10: (0.25273, 3.2956e-01, -7.2203e-01, 1.0283e+00, -9.5815e-01, 5.6696e-01, -2.113e-01, 4.5838e-02, -4.4031e-03, 0.0),
    11: (-0.45806, -1.2089e-02, -2.569e-01, 3.5709e-01, -3.4327e-01, 2.2401e-01, -9.7561e-02, 2.68e-02, -4.0929e-03, 2.5935e-04),
    12: (-84.354, 9.1257e-02, -1.8039e-01, 1.4493e-01, -9.4375e-02, 4.6866e-02, -1.5189e-02, 2.9219e-03, -2.9864e-04, 1.2284e-05),
    13: (0.44503, -4.3052e-01, 2.2019e-01, -7.94e-02, 4.0355e-02, -1.9833e-02, 6.0486e-03, -1.0477e-03, 9.5709e-05, -3.6e-06),
    14: (-1.1061, -4.3073e-01, 3.0697e-01, -1.7707e-01, 7.8161e-02, -2.4343e-02, 5.0168e-03, -6.4483e-04, 4.6658e-05, -1.4471e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11, 6: 13}  # number: front surface


def build(table, epd, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
