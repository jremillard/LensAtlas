"""US8451545B2/embodiment-3: miniature camera lens, 5 elements, 4.63 mm, f/3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.63 / 3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.729133, 0.54, (1.514, 56.8)),  # 1
    (16.442005, 0.037, None),
    (0.0, 0.08, None),  # 3: stop
    (3.265483, 0.286, (1.634, 23.8)),
    (1.760378, 0.459, None),  # 5
    (25.055158, 0.43, (1.535, 56.3)),
    (-8.400486, 0.62, None),
    (-8.665761, 1.189, (1.535, 56.3)),
    (-0.781227, 0.179, None),
    (-1.06701, 0.317, (1.535, 56.3)),  # 10
    (1.825101, 0.5, None),
    (0.0, 0.3, (1.517, 64.2)),
    (0.0, 0.512, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.862415, -1.32469e-02, 5.96622e-04, 3.43119e-02, -7.43163e-02, 7.09845e-02, -7.90063e-03),
    2: (4.92768, -5.46509e-02, 1.24935e-01, 1.21815e-01, -2.35931e-01, -4.36056e-01, 8.4229e-01),
    4: (1.346, -2.06564e-01, 3.23767e-01, -1.6561e-01, -3.21635e-01, 4.46849e-01, -3.78951e-02),
    5: (2.07884, -2.11683e-01, 2.06871e-01, -2.09521e-01, 3.68795e-02, -2.03284e-02, 2.30111e-02),
    6: (-1.0, -7.40763e-02, 6.85553e-03, 5.65525e-02, -3.50523e-02, 1.98654e-02, -4.6046e-03),
    7: (0.970317, -8.43509e-02, 1.71453e-02, -7.09585e-03, 1.30637e-02, 1.22518e-03, 5.57775e-05),
    8: (28.0474, -9.65149e-02, 2.19445e-02, -2.08034e-02, -1.32114e-04, 1.02925e-03, 4.95682e-05),
    9: (-3.95144, -7.62173e-02, 3.11453e-02, -1.2714e-02, 7.65809e-04, 4.85576e-04, -2.40731e-05),
    10: (-10.372, -4.05754e-02, 3.18238e-03, 1.71228e-03, -2.15933e-04, 9.12582e-06, -1.12356e-06),
    11: (-10.2215, -3.56613e-02, 5.43527e-03, -8.11033e-04, 2.83883e-05, 5.43234e-06, -2.92508e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
