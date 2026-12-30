"""Miniature camera lens, 7 elements, 1.53 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.075  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-1.8047, -0.10549, 0.019999, 0.0, 0.0, 0.0),
    2: (-0.6403, -0.029924, 0.055539, 0.0, 0.0, 0.0),
    3: (-10.0, 0.15504, -0.46335, 0.32921, -0.179, 0.0),
    4: (-10.0, -0.55093, 0.47787, -0.27791, 0.070353, 0.0),
    5: (-9.9956, -0.12236, -1.4212, 2.8452, -2.0855, 0.0),
    6: (-6.6535, 0.2188, -1.2917, 2.6563, -2.1628, 0.0),
    7: (-0.2244, 0.16318, 0.22619, -0.21248, 0.0, 0.0),
    8: (-4.4423, -0.067354, -0.056628, 0.17576, 0.0, 0.0),
    10: (0.0, -0.27354, 0.98077, -3.3141, 2.9002, 0.0),
    11: (-8.9574, -0.26411, 1.6531, -3.7171, 3.5954, 0.0),
    12: (-10.0, -0.20075, 0.326, 1.3545, -3.3904, 2.6298),
    13: (-1.32, -0.00063692, -0.11724, 0.74522, -0.36156, 0.0),
    14: (-6.388, -0.18158, 0.22969, -0.13521, 0.030687, 0.0),
    15: (0.0, -0.1013, 0.079502, -0.042843, 0.0067268, 0.0),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.3285, 0.2, 1.55),  # 1
    (0.5712, 0.7598, None),
    (-4.1658, 0.3235, 1.67),
    (19.4962, 0.03, None),
    (1.2688, 0.2231, 1.67),  # 5
    (2.6564, 0.1098, None),
    (1.7848, 0.4569, 1.55),
    (-1.1355, -0.1234, None),
    (0.0, 0.2226, None),
    (-20.232, 0.2155, 1.67),  # 10
    (1.5291, 0.1608, None),
    (472.6924, 0.3942, 1.55),
    (-1.1135, 0.8071, None),
    (-1.7418, 0.2, 1.55),
    (-15.5032, 0.3175, None),  # 15
    (0.0, 0.21, 1.52),
    (0.0, 0.2725, None),  # 17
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
