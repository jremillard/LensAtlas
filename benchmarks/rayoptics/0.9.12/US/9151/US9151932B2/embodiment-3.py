"""Mirror telephoto lens, 390 mm, f/5.11. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d13, d18, d20
    1: (1e10, 1.26, 76.4711, 1.029071),
    2: (4000.0, 22.26, 55.47098, 1.038376),
}


def rows(d13, d18, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (404.821, 8.0, 1.5168),  # 1
        (-962.912, 66.05, None),
        (-165.549, 6.0, 1.5168),
        (-255.521, -6.0, "mirror"),
        (-165.549, -63.05, None),  # 5
        (-75.195, -4.0, 1.6516),
        (-189.522, -1.0, None),
        (-1200.0, -2.0, 1.72342),
        (-180.628, 2.0, "mirror"),
        (-1200.0, 1.0, None),  # 10
        (-189.522, 4.0, 1.6516),
        (-75.195, 28.0, None),
        (0.0, d13, None),
        (-238.281, 3.5, 1.7995),
        (-30.786, 1.5, 1.691),  # 15
        (32.627, 10.85, None),
        (42.837, 4.0, 1.51823),
        (0.0, d18, None),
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
