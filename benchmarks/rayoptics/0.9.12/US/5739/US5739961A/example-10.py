"""Zoom lens, 13 elements, 1 to 12.64 mm, f/1.85 to 2.85. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14
EPD = 0.05  # no value depends on it

POSITIONS = {  # d7, d13, d20, d27
    1: (0.17, 4.48, 1.73, 0.9076826),
    2: (2.69, 1.44, 0.95, 2.230232),
    3: (4.37, 0.28, 1.92, 0.7837196),
}


def rows(d7, d13, d20, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (-22.354, 0.26, 1.84666),  # 1
        (5.376, 1.23, 1.51742),
        (-12.734, 0.04, None),
        (15.398, 0.65, 1.60342),
        (-18.466, 0.04, None),  # 5
        (4.777, 0.87, 1.60342),
        (-977.699, d7, None),
        (6.447, 0.17, 1.7725),
        (1.112, 0.62, None),
        (-2.134, 0.15, 1.6968),  # 10
        (2.771, 0.04, None),
        (2.435, 0.44, 1.84666),
        (-16.915, d13, None),
        (0.0, 0.33, None),
        (5.693, 0.65, 1.63854),  # 15
        (-5.861, 0.03, None),
        (3.664, 0.7, 1.56732),
        (-41.762, 0.13, None),
        (-4.724, 0.17, 1.69895),
        (6.276, d20, None),  # 20
        (3.722, 0.17, 1.84666),
        (1.871, 0.85, 1.51633),
        (-5.448, 0.03, None),
        (6.399, 0.54, 1.51633),
        (-9.08, 1.09, None),  # 25
        (0.0, 1.09, 1.51633),
        (0.0, d27, None),  # 27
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
