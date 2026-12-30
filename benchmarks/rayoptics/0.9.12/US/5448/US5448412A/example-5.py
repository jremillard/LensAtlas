"""Zoom lens, 15 elements, 100 to 400 mm, f/5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d13, d16, d24
    1: (2.12, 56.7, 18.77, 73.228559),
    2: (49.47, 2.93, 25.19, 73.248882),
}


def rows(d8, d13, d16, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (111.08, 9.0, 1.497),  # 1
        (958.2, 0.8, None),
        (48.825, 6.86, 1.48749),
        (57.041, 3.2, 1.7552),
        (44.602, 20.77, None),  # 5
        (90.766, 10.2, 1.48749),
        (-164.417, 3.3, 1.72047),
        (-578.755, d8, None),
        (-286.64, 1.8, 1.7725),
        (60.883, 3.8, None),  # 10
        (-69.086, 2.0, 1.755),
        (32.632, 4.3, 1.84666),
        (170.112, d13, None),
        (106.87, 5.8, 1.48749),
        (-38.112, 2.2, 1.8061),  # 15
        (-63.106, d16, None),
        (43.544, 4.7, 1.48749),
        (-278.882, 2.2, 1.76182),
        (349.224, 47.1, None),
        (63.953, 3.3, 1.56732),  # 20
        (-311.082, 2.69, None),
        (-42.664, 1.9, 1.7725),
        (48.917, 4.9, 1.58144),
        (-110.707, d24, None),  # 24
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
print(json.dumps(out))
