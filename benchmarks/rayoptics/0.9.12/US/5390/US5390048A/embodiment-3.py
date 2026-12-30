"""Projection lens, 9 elements, 59.412 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 859.7557  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (140.687, 3.0, 1.59143),  # 1
    (60.665, 11.0, None),
    (154.254, 13.0, 1.62408),
    (-226.9, 0.2, None),
    (125.469, 3.0, 1.66152),  # 5
    (41.048, 42.37, None),
    (363.713, 7.5, 1.62408),
    (-43.43, 2.0, 1.6966),
    (209.503, 74.79, None),
    (-216.06, 2.0, 1.79192),  # 10
    (167.098, 8.5, 1.51825),
    (-93.405, 0.3, None),
    (-795.107, 6.7, 1.51825),
    (-113.778, 0.2, None),
    (186.504, 8.5, 1.51825),  # 15
    (-135.537, 170.7167, None),  # 16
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
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["bf"] = focus(lens)
print(json.dumps(out))
