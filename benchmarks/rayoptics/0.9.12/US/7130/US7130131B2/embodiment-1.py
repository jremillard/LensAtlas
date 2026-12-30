"""Zoom lens for a projector, telecentric to the panel, 6 elements, 79 to 111 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d4, d6, d12, d13
    1: (48.36519, 21.86202, 5.67984, 35.159, 230.9954),
    2: (47.13912, 15.19551, 19.84944, 28.882, 230.6218),
    3: (46.18199, 9.6876, 32.62555, 22.5709, 230.3374),
    4: (45.51662, 5.01754, 44.25388, 16.278, 230.125),
    5: (45.1738, 1.00717, 54.88509, 10.0, 229.9732),
}


def rows(d4, d6, d12, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-280.591, 3.4521, 1.608957),  # 1
        (-54.6077, 0.1, None),
        (101.5751, 3.3972, 1.551048),
        (-160.6879, d4, None),
        (140.4359, 3.0, 1.663367),  # 5
        (64.318, d6, None),
        (-23.3781, 10.0, 1.755201),
        (216.9698, 2.8086, None),
        (-86.6894, 5.633, 1.715273),
        (-36.9573, 0.1, None),  # 10
        (188.4999, 10.4429, 1.665465),
        (-42.4311, d12, None),
        (0.0, d13, None),  # 13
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
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table)
out["f_4"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_4"] = focus(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table)
out["f_5"] = focal_length(lens)
lens = build(table, distance=distance)
out["image_5"] = focus(lens)
print(json.dumps(out))
