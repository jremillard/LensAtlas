"""Endoscope objective, 7 elements, 1.07 to 0.926 mm, f/3.05 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.046  # no value depends on it

POSITIONS = {  # d10, d16, d18
    1: (0.2121, 0.0528, 0.001627),
    2: (0.1274, 0.1375, 0.00225),
    3: (0.0245, 0.2404, 0.00222),
}


def rows(d10, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (0.4206, 0.0758, 1.51633),  # 1
        (0.746, 0.0489, None),
        (0.4673, 0.1223, 1.51633),
        (0.0, 0.0082, None),
        (0.0, 0.5153, 1.84666),  # 5
        (0.0, 0.0163, None),
        (-0.2218, 0.0285, 1.51633),
        (0.2218, 0.0285, None),
        (0.0, 0.0408, 1.883),
        (0.0, d10, None),  # 10
        (0.0, 0.1321, 1.72916),
        (-0.2214, 0.0432, 1.84666),
        (-0.3261, 0.0122, None),
        (0.4444, 0.1623, 1.58913),
        (-0.2503, 0.0506, 1.84666),  # 15
        (-0.5626, d16, None),
        (0.0, 0.0571, 1.51633),
        (0.0, d18, None),  # 18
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
