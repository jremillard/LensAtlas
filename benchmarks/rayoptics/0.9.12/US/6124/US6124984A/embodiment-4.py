"""Zoom lens, 9 elements, 1 to 2.833 mm, f/2.31 to 3.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

POSITIONS = {  # d5, d15, d19
    1: (2.91504, 0.41638, 0.370705),
    2: (1.37073, 1.26928, 0.370685),
    3: (0.41689, 2.76185, 0.370636),
}

ASPHERES = {  # surface: K, A4, A6, A8
    17: (1.0, 0.0852229, -0.0209, 0.000481258),
}  # fmt: skip


def rows(d5, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (5.5971, 0.1805, 1.8061),  # 1
        (1.3848, 0.3888, None),
        (-7.6324, 0.1528, 1.5168),
        (1.3383, 0.4444, 1.84666),
        (3.9968, d5, None),  # 5
        (0.0, 0.1389, None),
        (4.9313, 0.2777, 1.835),
        (-8.283, 0.0208, None),
        (1.4933, 0.8193, 1.67003),
        (-2.1814, 0.5277, 1.84666),  # 10
        (1.1523, 0.1875, None),
        (-8.3879, 0.2638, 1.6727),
        (-3.5878, 0.2222, None),
        (1.8812, 0.3472, 1.702),
        (26.2269, d15, None),  # 15
        (10.0165, 0.2638, 1.66547),
        (-5.4457, 0.1389, None),
        (0.0, 0.5319, 1.5168),
        (0.0, d19, None),  # 19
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
