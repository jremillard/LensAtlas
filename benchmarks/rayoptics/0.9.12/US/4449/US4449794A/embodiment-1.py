"""Relay lens, 4 elements, 62.5 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it
DISTANCE = 16.2  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (51.5, 5.0, 1.713),  # 1
    (-68.64, 35.7, None),
    (11.96, 3.0, 1.62041),
    (37.965, 3.0, None),
    (-15.952, 1.5, 1.64831),  # 5
    (10.98, 5.0, None),
    (67.3, 4.0, 1.62041),
    (-12.3, 100.2632, None),  # 8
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
lens = build(ROWS)
out["f"] = focal_length(lens)
lens = build(ROWS, distance=DISTANCE)
out["magnification"] = magnification(lens)
radius, thickness, index = ROWS[0]
out["front_lens"] = focal_length(build([(radius, thickness, index), (ROWS[1][0], 0.0, None)]))
out["rear_group"] = None  # this program cannot calculate it
print(json.dumps(out))
