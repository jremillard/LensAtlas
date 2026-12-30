"""Super wide zoom lens, 11 elements, 2.22 to 3.11 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.11  # no value depends on it

POSITIONS = {  # d7, d21, d23
    1: (18.97, 2.56, -0.001776),
    2: (11.19, 3.23, 0.00559),
    3: (4.7, 4.03, -0.002573),
}


def rows(d7, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (85.09, 1.01, 1.7725),  # 1
        (10.294, 5.7, None),
        (-61.646, 1.73, 1.60311),
        (38.745, 2.91, None),
        (-12.183, 1.93, 1.804),  # 5
        (8.855, 7.06, 1.74077),
        (-19.82, d7, None),
        (292.729, 7.6, 1.70154),
        (-10.773, 1.2, 1.84666),
        (-20.276, 0.1, None),  # 10
        (14.884, 2.51, 1.7725),
        (174.157, 1.9, None),
        (0.0, 0.5, 1.51633),
        (0.0, 1.9, None),
        (-19.479, 2.7, 1.84666),  # 15
        (7.755, 3.8, 1.64769),
        (-41.543, 0.1, None),
        (54.109, 4.72, 1.6968),
        (-17.172, 0.1, None),
        (12.827, 3.01, 1.7725),  # 20
        (65.826, d21, None),
        (0.0, 3.5, 1.49782),
        (0.0, d23, None),  # 23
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
