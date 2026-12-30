"""Camera lens, 8 elements, 85.02 to 90 mm, f/2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d16
    1: (2.63421, 55.736339),
    2: (7.07075, 39.935082),
    3: (1.1523, 62.243434),
}


def rows(d14, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (55.6538, 5.0, 1.716999),  # 1
        (-2603.3146, 0.1, None),
        (25.1841, 3.4, 1.6935),
        (38.3374, 1.6, None),
        (92.2896, 1.7, 1.61293),  # 5
        (22.1322, 5.51671, None),
        (0.0, 4.006, None),
        (-29.3026, 1.7, 1.6727),
        (196.5217, 12.5, 1.713),
        (-39.9515, 0.1, None),  # 10
        (334.0512, 3.5, 1.6968),
        (-73.685, 1.96096, None),
        (2514.2791, 7.0, 1.64831),
        (-49.2645, d14, None),
        (-45.2184, 2.0, 1.79631),  # 15
        (1264.399, d16, None),  # 16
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
