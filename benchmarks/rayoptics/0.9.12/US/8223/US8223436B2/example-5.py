"""Tele extender behind the lens, 11 elements, 1.98 times. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 1.0  # no value depends on it
DISTANCE = -48.99  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (74.075, 1.6, 1.883),  # 1
    (25.274, 2.62, None),
    (34.423, 5.2, 1.62588),
    (-66.863, 1.5, 1.713),
    (-99.511, 7.29, None),  # 5
    (-1362.683, 1.2, 1.72916),
    (19.314, 7.0, 1.64769),
    (-30.435, 0.52, None),
    (-32.0, 1.2, 1.883),
    (49.412, 2.62, None),  # 10
    (40.183, 4.6, 1.6134),
    (-52.456, 2.0, 1.94595),
    (-626.881, 4.16, None),
    (-43.713, 1.5, 1.83481),
    (74.821, 8.46, 1.65412),  # 15
    (-24.999, 0.95, None),
    (-71.68, 1.55, 1.84666),
    (-104.939, 52.91695, None),  # 18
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
out["m"] = magnification(lens)
print(json.dumps(out))
