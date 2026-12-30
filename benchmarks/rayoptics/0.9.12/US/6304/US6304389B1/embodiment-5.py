"""Zoom lens, 9 elements, 1 to 2.837 mm, f/2.59 to 4.22. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d16, d20
    1: (2.45187, 0.31041, 0.305741),
    2: (1.4419, 0.85279, 0.305689),
    3: (0.36459, 2.49435, 0.305468),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    18: (0.0, 0.0921138, -0.0107397, 0.00228032, -0.0303751),
}  # fmt: skip


def rows(d6, d16, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (2.9586, 0.1578, 1.804),  # 1
        (1.0963, 0.3337, None),
        (-7.7454, 0.1335, 1.62041),
        (2.0308, 0.0728, None),
        (1.6103, 0.3034, 1.84666),  # 5
        (3.7716, d6, None),
        (0.0, 0.1214, None),
        (3.1513, 0.267, 1.804),
        (-6.369, 0.0243, None),
        (1.3178, 0.4733, 1.6393),  # 10
        (-1.9806, 0.4854, 1.7847),
        (1.0076, 0.1092, None),
        (13.6664, 0.2366, 1.48749),
        (-3.6716, 0.54, None),
        (2.0634, 0.2731, 1.8044),  # 15
        (5.0199, d16, None),
        (15.3344, 0.3034, 1.66547),
        (-5.0113, 0.1214, None),
        (0.0, 0.4053, 1.5168),
        (0.0, d20, None),  # 20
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
