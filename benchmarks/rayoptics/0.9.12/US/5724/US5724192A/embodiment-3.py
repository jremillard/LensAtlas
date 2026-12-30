"""Zoom lens, 11 elements, 28.998 to 86.868 mm, f/3.7 to 10.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d14, d20
    1: (2.4, 7.85, 8.497303),
    2: (8.69, 1.56, 53.483167),
}


def rows(d4, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (-27.696, 1.8, 1.80518),  # 1
        (-42.929, 0.1, None),
        (-196.461, 2.22, 1.63854),
        (-30.051, d4, None),
        (-18.799, 0.85, 1.834),  # 5
        (8.349, 4.55, 1.72825),
        (-44.166, 0.1, None),
        (20.127, 5.39, 1.51823),
        (-9.729, 6.0, 1.834),
        (-14.594, 0.1, None),  # 10
        (43.443, 2.5, 1.5168),
        (-13.099, 0.8, 1.84666),
        (-29.593, 1.2, None),
        (0.0, d14, None),
        (94.437, 2.94, 1.72825),  # 15
        (-16.503, 0.1, None),
        (-22.748, 1.0, 1.7725),
        (32.976, 4.36, None),
        (-9.169, 1.2, 1.757),
        (-37.885, d20, None),  # 20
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
