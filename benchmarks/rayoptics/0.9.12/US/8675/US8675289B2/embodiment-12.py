"""US8675289B2/embodiment-12: miniature camera lens, 5 elements, 2.71 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 2.71 / 2.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.084, None),  # 1: stop
    (1.54163, 0.653, (1.53, 55.8)),
    (-5.4872, 0.193, None),
    (-2.16779, 0.22, (1.632, 23.4)),
    (-33.7323, 0.155, None),  # 5
    (-8.2249, 0.477, (1.53, 55.8)),
    (-0.82442, 0.225, None),
    (-0.62892, 0.334, (1.607, 26.6)),
    (-0.78559, 0.042, None),
    (18.8104, 0.645, (1.53, 55.8)),  # 10
    (1.21673, 0.35, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.282, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.270846, -3.70977e-02, -1.55611e-01, 4.38861e-01, -7.85688e-01, -1.10184e+00, 8.55185e-02, 0.0),
    3: (16.319, -2.82166e-01, -3.0827e-01, 2.43126e-01, -2.42846e-01, -3.22216e-02, -1.22676e-01, 0.0),
    4: (3.58687, -6.63548e-01, 8.77778e-01, -8.98718e-01, 1.10037e+00, -1.00783e-01, 7.84949e-02, 0.0),
    5: (20.0, -3.16595e-01, 4.65972e-01, -2.69993e-01, 2.02769e-01, -6.55537e-02, 4.88975e-02, 0.0),
    6: (18.0845, 4.69327e-02, -3.33287e-01, 4.96787e-01, 3.17823e-02, -1.69026e+00, 2.96067e+00, -1.77202e+00),
    7: (-0.42985, 2.87842e-01, -2.48538e-02, 3.76979e-02, 6.80149e-01, -5.15444e-01, 3.60367e-02, 0.0),
    8: (-0.939176, 2.14938e-01, -2.85728e-01, 1.17665e+00, -1.42442e+00, 4.77988e-01, 5.56508e-01, -3.8487e-01),
    9: (-0.549475, 1.48974e-01, 7.53822e-02, 1.66734e-02, 6.54607e-02, -5.52946e-02, -2.36456e-02, 5.69169e-02),
    10: (1.0, -2.39529e-01, 1.0374e-01, -4.96521e-02, 1.21381e-02, 5.31833e-03, -4.75049e-04, -6.22991e-04),
    11: (-5.51572, -9.54901e-02, 4.41261e-02, -2.07573e-02, 5.93182e-03, -9.41511e-04, 6.12254e-05, 0.0),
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
