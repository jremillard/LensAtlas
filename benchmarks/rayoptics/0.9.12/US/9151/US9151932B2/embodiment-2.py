"""Mirror telephoto lens, 390.1 mm, f/5.09. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d20
    1: (1e10, 1.26, 76.06633, 1.065888),
    2: (4000.0, 19.26, 58.06632, 1.089076),
}


def rows(d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (286.758, 10.0, 1.5168),  # 1
        (0.0, 54.24, None),
        (-155.243, 6.0, 1.5168),
        (-219.126, -6.0, "mirror"),
        (-155.243, -51.24, None),  # 5
        (-65.796, -5.0, 1.62041),
        (-128.185, -0.7, None),
        (-426.539, -2.0, 1.7995),
        (-148.398, 2.0, "mirror"),
        (-426.539, 0.7, None),  # 10
        (-128.185, 5.0, 1.62041),
        (-65.796, 26.5, None),
        (0.0, d13, None),
        (-199.365, 3.23, 1.7995),
        (-29.506, 1.0, 1.691),  # 15
        (33.557, 12.53, None),
        (46.374, 4.0, 1.51823),
        (0.0, d18, None),
        (0.0, 3.7, 1.5168),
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
