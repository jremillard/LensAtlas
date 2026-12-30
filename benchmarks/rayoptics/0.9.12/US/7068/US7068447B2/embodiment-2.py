"""Zoom lens, 4 elements, 2.2 to 4.4 mm, f/2.88 to 3.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 0.11  # no value depends on it

POSITIONS = {  # d2, d6, d8, d10
    1: (2.0, 0.5, 0.5, 1.41),
    2: (1.33, 0.58, 1.09, 1.41),
    3: (0.71, 0.87, 1.42, 1.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-2.8657, 0.0068484, -0.015907, 0.0023924, 0.0006707),
    2: (-0.5431, -0.13782, 0.094883, -0.31155, 0.12776),
    4: (0.2725, -0.017234, -0.026044, 0.0022771, 0.0060925),
    6: (1.1227, 0.0073109, -0.0024448, -0.0008073, 0.010818),
    8: (0.0, 0.068306, -0.062714, 0.19354, -0.1291),
}  # fmt: skip


def rows(d2, d6, d8, d10):
    """Surfaces 1 to 10: radius (0 is flat), thickness, index."""
    return [
        (1.80339, 0.6, 1.755),  # 1
        (0.75337, d2, None),
        (0.0, 0.2, None),
        (1.82154, 1.2, 1.806),
        (-1.3, 0.5, 1.839),  # 5
        (-2.40189, d6, None),
        (-1.32327, 0.5, 1.839),
        (-3.0371, d8, None),
        (0.0, 0.5, 1.517),
        (0.0, d10, None),  # 10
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
