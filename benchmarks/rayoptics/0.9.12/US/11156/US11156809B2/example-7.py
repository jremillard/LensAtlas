"""Lens for one eye of a stereo endoscope, 8 elements, 1.048 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.05  # no value depends on it

POSITIONS = {  # object distance, d9, d11
    1: (3.1, 1.11, 0.31),
    2: (6.1, 0.68, 0.75),
    3: (31.0, 0.25, 1.18),
}


def rows(d9, d11):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.46, 1.883),  # 1
        (1.136, 1.35, None),
        (13.38, 0.46, 1.7725),
        (3.255, 0.39, None),
        (-15.495, 0.77, 1.7725),  # 5
        (-2.684, 0.96, None),
        (37.688, 0.93, 1.7725),
        (-3.478, 0.0, None),
        (0.0, d9, None),
        (3.058, 0.77, 1.883),  # 10
        (1.859, d11, None),
        (2.776, 0.76, 1.7725),
        (-5.58, 0.46, None),
        (-3.099, 0.46, 1.92286),
        (6.198, 0.15, None),  # 15
        (4.411, 0.93, 1.7725),
        (-3.874, 0.15, None),
        (0.0, 1.55, 1.51633),
        (0.0, 0.0, None),  # 19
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_1"] = focus(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_2"] = focus(lens)
distance, *spaces = POSITIONS[3]
table = rows(*spaces)
lens = build(table, distance=distance)
out["image_3"] = focus(lens)
out["f_ratio"] = None  # this program cannot calculate it
print(json.dumps(out))
