"""Zoom lens, 14 elements, 1 to 10.921 mm, f/1.85 to 3.18. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d10, d13, d16, d25
    1: (0.133, 3.928, 0.987, 0.206, 0.153687),
    2: (3.077, 0.984, 0.296, 0.897, 0.151521),
    3: (3.827, 0.234, 0.783, 0.41, 0.153789),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, 0.002902, 0.01274, 0.0),
    12: (0.0, -0.008466, 0.001204, -0.001328),
    13: (0.0, 0.007066, 0.001354, -0.001378),
    16: (0.0, 0.01218, -0.002265, 0.0),
    20: (0.0, -0.006474, 0.004137, 0.003286),
    21: (0.0, -0.01442, -0.001006, 0.003559),
}  # fmt: skip


def rows(d5, d10, d13, d16, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (23.136, 0.171, 1.847),  # 1
        (4.899, 0.604, 1.697),
        (-23.81, 0.029, None),
        (4.772, 0.37, 1.883),
        (16.287, d5, None),  # 5
        (16.287, 0.114, 1.851),
        (1.607, 0.374, None),
        (-1.958, 0.095, 1.806),
        (1.539, 0.32, 1.923),
        (-36.839, d10, None),  # 10
        (0.0, 0.301, None),
        (3.271, 0.414, 1.583),
        (-6.445, d13, None),
        (2.464, 0.1, 1.923),
        (1.589, 0.514, 1.592),  # 15
        (-4.282, d16, None),
        (-19.482, 0.286, 1.946),
        (-1.826, 0.095, 1.847),
        (5.952, 0.133, 1.851),
        (1.901, 0.762, None),  # 20
        (3.562, 0.571, 1.694),
        (-2.229, 0.105, 1.847),
        (-3.586, 1.299, None),
        (0.0, 0.313, 1.517),
        (0.0, d25, None),  # 25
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
