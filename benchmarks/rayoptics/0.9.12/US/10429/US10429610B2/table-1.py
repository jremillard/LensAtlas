"""Miniature camera lens, 6 elements, 4.335 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (-0.45185, 0.003006, -0.0062995, -0.018916, 0.00070816, -0.0099368, 0.0047159, -0.0076611),
    2: (15.355, -0.12761, 0.090204, -0.036394, -0.0351, 0.0070592, 0.00475, -0.0032906),
    3: (31.052, -0.15256, 0.19028, -0.055824, -0.027038, 0.0054567, 0.0090849, -0.0051562),
    4: (5.5428, -0.03379, 0.073255, -0.026578, 0.020168, -0.032721, 0.042103, -0.021622),
    5: (0.0, -0.068809, -0.015363, -0.013862, -0.011942, 0.034038, -0.018936, 0.018443),
    6: (-24.305, -0.07446, -0.019137, 0.010152, 0.0065766, -0.01285, 0.009421, -0.0011724),
    7: (-29.537, -0.12693, 0.071327, -0.01376, -0.00021754, 0.0025506, -0.0012825, 9.4631e-05),
    8: (-7.8418, -0.1211, 0.059871, -0.0012133, -0.002126, -0.00031964, 0.00011448, -1.3927e-06),
    9: (-1.1238, -0.060155, 0.00074847, 0.00060671, -0.00091888, 0.00058063, -0.00019426, 2.0449e-05),
    10: (0.0, 0.027076, -0.028764, 0.0089405, -0.0015894, 0.00016865, -1.6725e-05, 1.0829e-06),
    11: (-1.7234, 0.022091, -0.015703, 0.0058171, -0.00099035, 8.9637e-05, -4.2319e-06, 8.3989e-08),
    12: (-15.768, 0.0046159, -0.0083231, 0.0026504, -0.00051177, 5.2726e-05, -2.6549e-06, 5.9698e-08),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.941, 0.455, 1.713),  # 1
    (6.652, 0.046, None),
    (6.549, 0.253, 1.6448),
    (3.189, 0.391, None),
    (-18.957, 0.705, 1.5439),  # 5
    (-4.656, 0.328, None),
    (-3.604, 0.317, 1.6355),
    (-12.033, 0.316, None),
    (3.816, 0.524, 1.713),
    (-13.51, 0.83, None),  # 10
    (-1.491, 0.296, 1.5352),
    (-9.179, 0.35, None),
    (0.0, 0.21, 1.5168),
    (0.0, 0.176, None),  # 14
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
