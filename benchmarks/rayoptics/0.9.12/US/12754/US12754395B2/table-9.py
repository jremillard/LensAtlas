"""Camera lens, 6 elements, 12.4 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.62  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20
    1: (-0.0241363, 0.000161007, -0.000111236, -9e-06, -1.1e-05, 7.03485e-08, 1.22724e-08, -1.47646e-09, 0.0, 0.0),
    2: (0.217275, 6.8e-05, -3.6e-05, -4.3e-05, 3e-06, 1.1443e-07, 6.59404e-09, -6.81024e-10, 0.0, 0.0),
    3: (-2.40385, -0.000104574, 8e-05, 5.7e-05, 7e-06, -1.91313e-07, 1.65789e-09, 9.05581e-09, 3.09321e-09, 0.0),
    4: (-3.44309, -0.000248709, -0.000180565, -9.6e-05, -1.3e-05, 1e-06, 6.39245e-08, 1.00966e-08, 9.16931e-09, 6.94183e-09),
    5: (0.452972, -8.1e-05, -0.000245949, -7.8e-05, -1.7e-05, -4.47129e-07, 7.43724e-08, -2.0345e-08, -4.90123e-08, -3.50081e-08),
    6: (-0.134209, 0.00103764, 0.000859886, 0.000257213, 2.3e-05, -7e-06, -3e-06, -1e-06, -2.54852e-07, -8.51933e-08),
    7: (-0.250018, 0.000772543, -0.000104821, 2e-05, 2.9e-05, -1.7e-05, -1e-06, 5.55648e-09, 2.52742e-07, 2.87657e-07),
    8: (7.49777, 0.000611142, -0.00164899, -0.000509402, -1.5e-05, -1.8e-05, 4e-06, 1e-06, 1e-06, 2e-06),
    9: (12.5204, -0.00318624, -0.000464782, -5e-06, 4e-06, 2e-06, 2.61276e-07, -3.62716e-08, -3.32058e-08, -1.27029e-08),
    10: (99.0, -0.00392654, 2.8e-05, -9e-06, 1.60168e-07, 1e-06, 1.64289e-07, 2.15688e-08, -8.38672e-09, -8.98591e-09),
    11: (-2.02912, 0.00705886, 0.000511971, 0.000160795, -3e-05, -4.99382e-07, 2e-06, -2.1769e-07, -3.08058e-09, -8.50459e-10),
    12: (-0.833433, 0.0083632, 0.000560648, 0.000164522, 4.07983e-05, 8.73278e-06, -1.46435e-06, -5.44712e-07, -6.86539e-08, 3.30339e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (3.5752, 0.8631, 1.537),  # 1
    (6.0232, 0.2, None),
    (5.3486, 0.8001, 1.537),
    (5.3305, 0.7164, None),
    (6.5618, 1.0395, 1.537),  # 5
    (-9.8226, 0.1917, None),
    (-7.0707, 0.7942, 1.62),
    (5.4758, 3.4089, None),
    (15.7602, 0.5706, 1.679),
    (493.04, 0.7046, None),  # 10
    (3.5774, 1.1625, 1.537),
    (3.2189, 1.8397, None),
    (0.0, 0.11, 1.517),
    (0.0, 0.9065, None),  # 14
]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
