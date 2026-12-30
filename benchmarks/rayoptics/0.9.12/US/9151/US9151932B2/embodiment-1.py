"""Mirror telephoto lens, 390 mm, f/5.04. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d16, d18, d20
    1: (1e10, 1.26, 21.8791, 76.35443, 1.011176),
    2: (3849.97647, 20.17915, 2.95994, 76.35443, 1.019147),
}


def rows(d13, d16, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (337.244, 9.0, 1.5168),  # 1
        (0.0, 68.0, None),
        (-203.289, 8.0, 1.5168),
        (-286.926, -8.0, "mirror"),
        (-203.289, -65.0, None),  # 5
        (-91.576, -5.0, 1.56883),
        (-183.781, -0.7, None),
        (-934.948, -4.0, 1.7495),
        (-227.402, 4.0, "mirror"),
        (-934.948, 0.7, None),  # 10
        (-183.781, 5.0, 1.56883),
        (-91.576, 26.5, None),
        (0.0, d13, None),
        (607.336, 3.23, 1.7495),
        (-39.368, 1.0, 1.697),  # 15
        (43.456, d16, None),
        (55.943, 4.0, 1.48749),
        (560.823, d18, None),
        (0.0, 2.8, 1.5168),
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
# The patent leaves out the minus sign.
out["m_2"] = abs(magnification(lens))
print(json.dumps(out))
