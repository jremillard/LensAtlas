"""Miniature camera lens, 4 elements, 2.16 mm, f/1.949. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.11  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (3.3235, -0.11808, -2.4193, 28.171, -205.09, 812.7, -1672.8, 1389.8),
    2: (-20.072, -0.78722, 1.0437, -1.9622, 0.24976, 13.073, -36.687, 31.718),
    3: (-20.564, -1.1642, 1.4959, -4.7477, 28.27, -75.449, 94.041, -45.229),
    4: (0.13547, -0.61466, 0.44555, -0.52467, 1.9246, -4.3344, 4.8001, -2.0761),
    5: (-7.3953, 0.43163, -0.9083, 1.144, -1.9103, 2.8074, -1.5404, 0.064618),
    6: (-0.90115, 0.59155, 0.31361, -4.9515, 15.225, -23.365, 18.395, -5.7556),
    7: (-17.888, -0.1705, -0.16758, -0.095144, 0.82376, -1.2452, 0.82896, -0.20584),
    8: (-3.8547, -0.30207, 0.30165, -0.29273, 0.20774, -0.097578, 0.026351, -0.003073),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.366, 0.512, 1.5439),  # 1
    (-3.7, 0.172, None),
    (5.259, 0.306, 1.64),
    (1.694, 0.166, None),
    (-6.599, 0.681, 1.5439),  # 5
    (-0.681, 0.06, None),
    (1.026, 0.3, 1.5439),
    (0.446, 0.498, None),
    (0.0, 0.11, 1.5168),
    (0.0, 0.409, None),  # 10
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
