"""Zoom lens, 6 elements, 3.4 to 25.6 mm, f/4.1 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.17  # no value depends on it

POSITIONS = {  # d4, d8, d13, d15
    1: (0.8, 9.171, 1.0, 1.906709),
    2: (6.167, 4.182, 3.122, 1.906098),
    3: (12.484, 0.883, 2.603, 1.901258),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    7: (0.0, -0.0048772, -0.0013966, 0.0004182, -3.9409e-05, -6.0915e-08),
    8: (0.0, -0.010819, -0.002334, 0.0015596, -0.00034466, 2.4376e-05),
    12: (0.0, -0.035114, -0.0049822, -0.0014583, 0.00057363, -1.7545e-05),
    13: (0.0, -0.0285, -0.0043096, 0.0012786, 0.00017487, 0.00025779),
}  # fmt: skip


def rows(d4, d8, d13, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (15.57, 0.6, 1.8335),  # 1
        (10.06, 0.238, None),
        (10.866, 2.314, 1.7725),
        (-271.014, d4, None),
        (23.516, 0.6, 1.7725),  # 5
        (2.671, 0.884, None),
        (2.887, 1.106, 1.8335),
        (2.886, d8, None),
        (0.0, 1.367, None),
        (2.296, 1.617, 1.48749),  # 10
        (-32.186, 0.614, None),
        (4.838, 0.584, 1.8335),
        (2.994, d13, None),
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
