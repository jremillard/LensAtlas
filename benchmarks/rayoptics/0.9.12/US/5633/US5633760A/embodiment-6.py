"""Zoom lens, 7 elements, 28.382 to 54.881 mm, f/4.1 to 8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d14
    1: (13.2903, 6.72892),
    2: (7.2675, 20.784934),
    3: (3.3906, 38.280625),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (6.544, 3.391e-05, -1.54e-07, 3.361e-09, -2.976e-11),
    11: (1.274, 3.779e-05, 1.243e-07, -7.186e-10, 2.901e-11),
}  # fmt: skip


def rows(d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, index."""
    return [
        (-60.063, 1.507, 1.7424),  # 1
        (42.7585, 5.0232, None),
        (25.0281, 4.1441, 1.6727),
        (-29.8529, 0.7535, None),
        (-13.984, 1.2558, 1.72342),  # 5
        (14.381, 3.0139, 1.5168),
        (-17.4678, 0.1256, None),
        (35.77, 2.5116, 1.48749),
        (-15.556, 1.5069, None),
        (0.0, d10, None),  # 10
        (-27.7559, 3.3907, 1.7424),
        (-20.4938, 5.2744, None),
        (-10.6266, 1.2558, 1.62041),
        (-74.4547, d14, None),  # 14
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
