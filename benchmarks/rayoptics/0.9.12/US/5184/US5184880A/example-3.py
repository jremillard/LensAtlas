"""Anamorphic attachment with a basic lens, 2 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (394.285, 15.291, 1.78831),  # 1
    (-331.901, 6.116, 1.78472),
    (0.0, 96.425, None),
    (0.0, 10.92, 1.78472),
    (-257.733, 4.16, 1.78831),  # 5
    (313.35, 4.6, None),
    (0.0, 4.255, 1.78831),
    (0.0, 10.5, 1.78472),
    (0.0, 57.78, None),
    (0.0, 3.255, 1.78472),  # 10
    (0.0, 7.44, 1.78831),
    (0.0, 49.8, None),
    (51.68, 18.9, 1.5168),
    (0.0, 86.56936, None),  # 14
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
out["f_y"] = focal_length(lens)
out["f_x"] = None  # this program cannot calculate it
print(json.dumps(out))
