"""Zoom lens, 7 elements, 39.9007 to 123.5028 mm, f/5.74 to 11.98. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d14
    1: (2.2046, 13.2667, 11.1723),
    2: (8.5849, 5.131, 37.1314),
    3: (14.3349, 0.8, 57.5245),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (-2.8225, -5.2595e-05, 2.5053e-06, -1.923e-07, 5.4444e-09),
    11: (-10.0, 5.5733e-05, 1.4444e-07, -3.4156e-11, -4.6939e-11),
    12: (8.7109, 1.1916e-05, 1.0025e-06, -2.1225e-08, 1.3722e-10),
}  # fmt: skip


def rows(d3, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (23.2943, 2.8, 1.497),  # 1
        (-42.396, 0.8, 1.6727),
        (-144.4834, d3, None),
        (-15.7429, 1.25, 1.83481),
        (30.634, 1.6, 1.62004),  # 5
        (-45.2733, 2.65, None),
        (0.0, 1.0, None),
        (25.9836, 2.2, 1.5145),
        (-13.8869, 0.1, None),
        (0.0, d10, None),  # 10
        (-89.3279, 2.3, 1.68893),
        (-26.9718, 3.6, None),
        (-9.2997, 1.0, 1.804),
        (-59.7582, d14, None),  # 14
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
