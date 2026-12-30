"""Projection lens, 14 elements, 15.98 mm, f/2.29. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent
EPD = 0.8  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (32.325, 1.2, 1.834),  # 1
    (15.076, 5.5, None),
    (-169.279, 2.47, 1.80518),
    (-38.056, 0.2, None),
    (231394.363, 1.2, 1.7725),  # 5
    (15.501, 4.83, None),
    (-33.059, 1.4, 1.80518),
    (18.494, 7.75, 1.7495),
    (-32.396, 0.6, None),
    (185.517, 3.87, 1.80518),  # 10
    (-43.625, 2.88, None),
    (-22.063, 3.63, 1.48749),
    (-17.956, 26.98, None),
    (-49.144, 4.0, 1.5168),
    (-18.736, 1.83, None),  # 15
    (-15.306, 1.0, 1.8061),
    (21.679, 6.29, 1.60342),
    (-27.234, 0.2, None),
    (43.767, 6.57, 1.497),
    (-22.619, 0.2, None),  # 20
    (40.18, 1.2, 1.834),
    (15.932, 7.47, 1.48749),
    (-137.785, 34.0, None),
    (-100.0, 3.0, 1.7725),
    (-44.0, 0.63, None),  # 25
    (0.0, 3.0, 1.48745),
    (0.0, 0.6276995, None),  # 27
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
lens = build(ROWS)
out["f"] = focal_length(lens)
print(json.dumps(out))
