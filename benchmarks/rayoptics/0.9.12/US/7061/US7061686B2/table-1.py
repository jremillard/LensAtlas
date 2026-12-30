"""Zoom lens, 9 elements, 6.39 to 27.16 mm, f/2.88 to 4.57. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.32  # no value depends on it

POSITIONS = {  # d3, d9, d16, d18
    1: (0.7, 12.668, 6.2413, 6.030425),
    2: (10.3807, 3.6276, 11.1178, 7.701683),
    3: (17.4976, 0.5852, 21.0512, 6.030177),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-3.5765, 0.0011581, -9.55e-06, 2.2307e-08, 4.0283e-09),
    15: (7.117, 0.00073841, 0.00039143, -1.0685e-05, -3.0515e-08),
    16: (-10.0, 0.00079978, 0.00042205, -1.0964e-05, 1.0713e-06),
}  # fmt: skip


def rows(d3, d9, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (40.2543, 0.9, 1.84666),  # 1
        (26.049, 2.8, 1.755),
        (-1909.4996, d3, None),
        (37.9055, 1.0, 1.7945),
        (7.0398, 2.45, None),  # 5
        (-61.1984, 0.7, 1.7725),
        (10.3694, 1.2, None),
        (11.9637, 1.8, 1.84666),
        (134.7168, d9, None),
        (0.0, 2.0, None),  # 10
        (5.3928, 2.25, 1.72916),
        (-42.5477, 0.8, None),
        (-16.5589, 0.65, 1.80809),
        (13.3606, 0.45, None),
        (-12.4508, 0.9, 1.7945),  # 15
        (-11.0987, d16, None),
        (12.3487, 2.3, 1.497),
        (-9944.9996, d18, None),  # 18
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
