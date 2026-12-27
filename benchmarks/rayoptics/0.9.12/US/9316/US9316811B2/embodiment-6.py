"""US9316811B2/embodiment-6: miniature camera lens, 6 elements, 5.55 mm, f/2.28. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 5.55 / 2.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.002, 0.837, (1.544, 55.9)),  # 1
    (-47.592, -0.041, None),
    (0.0, 0.139, None),  # 3: stop
    (-5.196, 0.25, (1.634, 23.8)),
    (-100.0, 0.288, None),  # 5
    (5.85, 0.365, (1.544, 55.9)),
    (13.262, 0.436, None),
    (-4.279, 0.752, (1.634, 23.8)),
    (-4.459, 0.222, None),
    (-101.272, 0.869, (1.583, 30.2)),  # 10
    (4.594, 0.277, None),
    (3.465, 1.009, (1.535, 55.7)),
    (2.644, 0.3, None),
    (0.0, 0.175, (1.517, 64.2)),
    (0.0, 0.544, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.0001, 8.6777e-03, 6.9754e-03, -7.2223e-03, -7.3052e-03, 1.4893e-02, -1.0043e-02, 2.0877e-03),
    2: (-90.0, -2.2733e-02, 9.4701e-03, -4.1389e-02, 9.0885e-02, -1.002e-01, 5.2493e-02, -1.0545e-02),
    4: (-90.0, -6.1707e-02, 1.3636e-01, -2.1748e-01, 2.9856e-01, -2.641e-01, 1.2851e-01, -2.5336e-02),
    5: (-90.0, 1.7679e-02, -8.7136e-03, 3.7975e-02, -3.3205e-02, 7.9529e-03, 4.5922e-03, -1.1971e-03),
    6: (-36.912, -2.9398e-02, 5.2942e-03, -9.6158e-02, 1.9316e-01, -1.8091e-01, 8.409e-02, -1.4374e-02),
    7: (0.38823, -1.5742e-02, -4.472e-02, 3.3241e-02, -4.4519e-02, 5.4013e-02, -3.5063e-02, 8.76e-03),
    8: (0.25581, 1.8109e-02, -7.995e-02, 6.4696e-02, -3.5318e-02, -2.1465e-02, 3.3589e-02, -1.201e-02),
    9: (-6.4759, 4.7322e-02, -8.8378e-02, 6.8608e-02, -4.4493e-02, 1.9282e-02, -4.5181e-03, 4.6651e-04),
    10: (-32.76, 2.281e-02, -5.9943e-02, 3.218e-02, -1.4906e-02, 2.8033e-03, 1.4445e-04, -5.719e-05),
    11: (-37.7, -3.5218e-02, 2.5381e-02, -1.3627e-02, 3.9581e-03, -6.4722e-04, 5.7048e-05, -2.1255e-06),
    12: (-1.3691, -1.3266e-01, 5.1058e-02, -1.2479e-02, 2.0818e-03, -2.2703e-04, 1.4398e-05, -3.9957e-07),
    13: (-1.1739, -7.7262e-02, 2.1143e-02, -4.8257e-03, 7.4383e-04, -6.9351e-05, 3.5063e-06, -7.4039e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
