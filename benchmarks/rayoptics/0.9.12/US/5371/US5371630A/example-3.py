"""Zoom lens, 13 elements, 5.5 to 42 mm, f/1.2 to 1.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 0.27  # no value depends on it

POSITIONS = {  # d5, d11, d13, d29
    1: (0.8, 21.75, 1.01, 4.030118),
    2: (14.0, 5.86, 3.7, 4.030771),
    3: (20.48, 2.02, 1.06, 4.02627),
}


def rows(d5, d11, d13, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (46.693, 1.3, 1.84666),  # 1
        (26.447, 6.02, 1.60311),
        (1420.486, 0.1, None),
        (25.433, 4.04, 1.6968),
        (74.022, d5, None),  # 5
        (29.638, 1.0, 1.804),
        (6.353, 3.75, None),
        (-16.704, 1.0, 1.7725),
        (26.633, 0.1, None),
        (15.299, 2.15, 1.84666),  # 10
        (883.179, d11, None),
        (-19.85, 1.0, 1.69917),
        (-1108.433, d13, None),
        (161.168, 3.19, 1.7725),
        (-15.089, 0.1, None),  # 15
        (18.854, 2.43, 1.7725),
        (-78.142, 1.39, None),
        (-17.347, 1.0, 1.84666),
        (-58.098, 1.2, None),
        (0.0, 0.5, 1.51633),  # 20
        (0.0, 5.88, None),
        (14.395, 2.25, 1.5648),
        (-32.877, 0.1, None),
        (24.407, 0.8, 1.84666),
        (7.277, 1.01, None),  # 25
        (13.957, 1.5, 1.7725),
        (-52.94, 1.9, None),
        (0.0, 4.7, 1.51633),
        (0.0, d29, None),  # 29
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
