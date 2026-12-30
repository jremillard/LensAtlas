"""Miniature camera lens, 7 elements, 4.367 mm, f/1.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.22  # no value depends on it

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    1: (0.50226, -0.014284, 0.025602, -0.049996, 0.047395, -0.025999, 0.00856, -0.0015363),
    2: (567.91, -0.053058, 0.092456, -0.097796, 0.063144, -0.023871, 0.0042725, -0.00048268),
    3: (6.0695, -0.16747, 0.19521, -0.20796, 0.15367, -0.07906, 0.023118, -0.003108),
    4: (0.81602, -0.14826, 0.1622, -0.20832, 0.19146, -0.11697, 0.039166, -0.0056033),
    5: (23.918, -0.034441, -0.0052511, -0.016968, 0.015157, -0.0061204, 0.0015038, -0.00038898),
    6: (24.138, -0.050487, -0.0031343, -0.020752, 0.012591, -0.0070312, 0.0015018, 5.5041e-05),
    7: (-6.7684, -0.042986, 0.002013, -0.019987, 0.011724, -0.0071352, 0.001685, -8.3344e-05),
    8: (4.6872, -0.033728, 0.012884, -0.035729, 0.017268, 0.0058535, -0.0068371, 0.0016686),
    9: (-4.1334, 0.013187, 0.011392, -0.068712, 0.070049, -0.029025, 0.0048568, -0.00022576),
    10: (-0.14849, 0.071144, -0.063124, 0.050824, -0.020503, 0.0049654, -0.00081058, 7.144e-05),
    11: (-11.511, 0.071144, -0.082136, 0.041546, -0.015232, 0.0029211, -0.00020609, -5.5202e-07),
    12: (-10.908, 0.046054, -0.029411, 0.0047914, -0.00028424, -1.5523e-05, -7.021e-07, -3.9937e-08),
    13: (-1.1284, -0.18742, 0.057, -0.0091257, 0.00075224, -0.00038045, -1.9427e-06, 1.0471e-07),
    14: (-0.80211, -0.17632, 0.059865, -0.017129, 0.0032707, 9.8853e-06, 2.3928e-05, -6.1954e-07),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (2.139, 0.679, 1.5385),  # 1
    (31.782, 0.071, None),
    (3.78, 0.263, 1.69),
    (2.113, 0.302, None),
    (6.9, 0.371, 1.5449),  # 5
    (7.198, 0.16, None),
    (6.178, 0.402, 1.5449),
    (-9.633, 0.36, None),
    (-1.528, 0.245, 1.6355),
    (-2.111, 0.039, None),  # 10
    (2.708, 0.459, 1.5449),
    (3.941, 0.304, None),
    (2.136, 0.707, 1.5403),
    (1.529, 0.432, None),
    (0.0, 0.21, 1.5168),  # 15
    (0.0, 0.553, None),  # 16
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
