"""Miniature camera lens, 4 elements, 5.15 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 0.26  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16, A18, A20, A22
    1: (-2.902, -0.08511, 0.5351, -1.385, 2.005, -1.454, 0.4039, 0.0, 0.0, 0.0, 0.0),
    2: (-3.0, -0.1724, 0.4064, -0.3218, -0.2376, 0.3672, 0.1344, -0.1543, -0.152, -0.02943, 0.1175),
    3: (0.4316, -0.08622, 0.04339, -0.02947, 0.1272, -0.1773, -0.02869, 0.08523, 0.03695, -0.01588, -0.008712),
    4: (-1.676, -0.0377, 0.07382, -0.2995, 0.5424, -0.2374, -0.2234, 0.08789, 0.1399, 0.01729, -0.05998),
    5: (-0.7591, -0.07512, 0.02566, -0.1831, 0.132, 0.2832, -0.2568, -0.1866, 0.1189, 0.1675, -0.1058),
    6: (-1.0, -0.04779, -0.1787, 0.1136, 0.1043, -0.177, 0.1729, -0.08496, -0.05505, 0.08543, -0.02747),
    7: (-1.004, 0.09147, -0.4446, 0.512, -0.5744, 0.6125, -0.496, 0.273, -0.09417, 0.01816, -0.001488),
    8: (-1.355, 0.1139, -0.4173, 0.3742, -0.08794, -0.265, 0.4075, -0.2885, 0.1136, -0.02394, 0.002109),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (1.9718, 0.6696, 1.544),  # 1
    (-27.967, 0.0731, None),
    (3.4409, 0.4688, 1.632),
    (1.5135, 0.5952, None),
    (12.8034, 0.4337, 1.632),  # 5
    (11.4762, 0.8337, None),
    (2.1428, 0.9125, 1.544),
    (2.418, 1.0, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.4334, None),  # 10
    (0.0, 0.004074, None),  # 11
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
