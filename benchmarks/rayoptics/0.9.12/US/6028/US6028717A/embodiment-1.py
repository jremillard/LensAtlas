"""Zoom lens, 6 elements, 3.4 to 19.3 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d9, d13, d15
    1: (0.8, 6.461, 2.397, 1.084, 2.497698),
    2: (4.864, 3.604, 1.437, 2.933, 2.492364),
    3: (8.554, 0.9, 1.3, 4.184, 2.492275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0013551, 0.0044693, -0.0050477, 0.0023757, -0.00034931),
    8: (0.0, -0.0064755, 0.0035527, -0.0041239, 0.0018282, -0.00026989),
    12: (0.0, -0.053322, 0.0041161, -0.0084613, 0.0047749, -0.0010144),
    13: (0.0, -0.034433, 0.010406, -0.0073665, 0.0051159, -0.00095123),
}  # fmt: skip


def rows(d4, d8, d9, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (10.242, 0.55, 1.8335),  # 1
        (7.03, 0.275, None),
        (7.438, 1.839, 1.7725),
        (65.016, d4, None),
        (-61.856, 0.6, 1.7725),  # 5
        (2.127, 1.175, None),
        (-46.311, 0.878, 1.8335),
        (-10.482, d8, None),
        (0.0, d9, None),
        (2.115, 1.538, 1.48749),  # 10
        (-106.252, 0.801, None),
        (-36.258, 0.5, 1.8335),
        (9.906, d13, None),
        (0.0, 4.2, 1.5168),
        (0.0, d15, None),  # 15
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
