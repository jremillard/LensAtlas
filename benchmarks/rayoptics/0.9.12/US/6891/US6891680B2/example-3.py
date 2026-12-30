"""Zoom lens, 24 elements, 204 to 392 mm, f/4.08. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d16, d23, d28, d47
    1: (1e10, 72.98056, 28.12323, 6.67272, 24.24142, 44.83193, 85.01905),
    2: (1e10, 72.98056, 28.12323, 48.23853, 13.66375, 13.8438, 85.01905),
    3: (1e10, 72.98056, 28.12323, 69.05568, 3.51157, 3.17881, 85.01905),
    4: (1564.4436, 99.07534, 2.02845, 6.67272, 24.24142, 44.83193, 85.01905),
    5: (1564.4436, 99.07534, 2.02845, 48.23853, 13.66375, 13.8438, 85.01905),
    6: (1564.4436, 99.07534, 2.02845, 69.05568, 3.51157, 3.17881, 85.01905),
}


def rows(d9, d14, d16, d23, d28, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, index."""
    return [
        (0.0, 4.0, 1.5168),  # 1
        (0.0, 1.2, None),
        (374.1092, 5.3, 1.80384),
        (154.7822, 19.0, 1.49782),
        (-821.8595, 0.2, None),  # 5
        (158.3504, 11.5, 1.49782),
        (579.5842, 0.2, None),
        (194.6656, 11.0, 1.49782),
        (1705.8611, d9, None),
        (-303.7329, 2.9, 1.788),  # 10
        (144.5685, 9.0, None),
        (-316.2813, 4.0, 1.84666),
        (-206.3012, 2.9, 1.603),
        (461.6225, d14, None),
        (-1259.1676, 5.4, 1.84042),  # 15
        (-127.2577, d16, None),
        (-401.4289, 1.9, 1.6968),
        (134.8197, 2.05, None),
        (662.6791, 4.5, 1.84666),
        (-77.1176, 1.9, 1.64),  # 20
        (87.7254, 3.94, None),
        (-60.1053, 1.9, 1.64),
        (-205.3204, d23, None),
        (345.5976, 3.5, 1.603),
        (-345.5976, 0.5, None),  # 25
        (971.0425, 6.0, 1.603),
        (-45.2978, 1.9, 1.79504),
        (-87.2469, d28, None),
        (0.0, 0.0, None),
        (118.1376, 2.0, 1.80384),  # 30
        (73.2281, 4.5, 1.603),
        (-646.0891, 0.1, None),
        (65.4667, 4.0, 1.603),
        (159.639, 22.0, None),
        (0.0, 2.44, None),  # 35
        (440.216, 3.3, 1.84666),
        (-72.192, 1.6, 1.741),
        (57.121, 4.5, None),
        (-462.274, 1.6, 1.741),
        (110.561, 4.66, None),  # 40
        (302.8573, 4.0, 1.49782),
        (-90.4568, 0.1, None),
        (67.4726, 6.5, 1.64),
        (-67.4726, 1.7, 1.84666),
        (508.2043, 3.0, None),  # 45
        (0.0, 2.0, 1.5168),
        (0.0, d47, None),  # 47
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
distance, *spaces = POSITIONS[4]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_4"] = magnification(lens)
distance, *spaces = POSITIONS[5]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_5"] = magnification(lens)
distance, *spaces = POSITIONS[6]
table = rows(*spaces)
lens = build(table, distance=distance)
out["magnification_6"] = magnification(lens)
print(json.dumps(out))
