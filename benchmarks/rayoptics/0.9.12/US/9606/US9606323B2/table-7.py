"""Miniature camera lens, 6 elements, 4.572 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 2
EPD = 0.23  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-0.0741, -0.003965, -0.00383, -0.01561, 0.017126, -0.014429),
    2: (-66.2297, 0.04853, -0.03182, -0.046034, -0.001334, 0.028019),
    3: (-99.0, 0.072251, 0.015137, -0.071011, 0.011572, 0.03928),
    4: (-20.6147, 0.104574, -0.01581, 0.044899, -0.016522, -0.018792),
    5: (15.27987, -0.105594, 0.077662, 0.006818, -0.004678, -0.015546),
    6: (7.779961, -0.091696, 0.032247, 0.049058, -0.020148, -0.02055),
    7: (-35.9819, -0.015217, -0.06781, 0.040835, 0.006372, -0.01552),
    8: (-99.0, -0.01759, -0.05038, 0.034878, -0.016749, 0.012659),
    9: (-27.1327, 0.066776, -0.09085, 0.021514, -0.010423, 0.006811),
    10: (-10.5358, 0.129261, -0.10206, 0.022351, 0.000975, -0.00108),
    11: (-17.8268, -0.049192, 0.001556, 0.001573, -0.000173, -2e-06),
    12: (-7.78179, -0.038898, 0.006454, -0.001401, 0.000214, -2.2e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.627, 0.727, 1.535),  # 1
    (-5.612, 0.03, None),
    (-27.882, 0.3, 1.64),
    (2.813, 0.447, None),
    (-4.97, 0.304, 1.535),  # 5
    (-4.622, 0.08, None),
    (-8.425, 0.34, 1.64),
    (-6.038, 0.52, None),
    (-1.685, 0.34, 1.535),
    (-2.525, 0.03, None),  # 10
    (1.562, 0.742, 1.535),
    (1.323, 0.306, None),
    (0.0, 0.3, 1.517),
    (0.0, 0.756, None),
    (0.0, -0.002456, None),  # 15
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
