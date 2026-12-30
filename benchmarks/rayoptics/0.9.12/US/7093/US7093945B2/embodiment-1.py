"""Endoscope camera objective with laser and infrared filters. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8  # not given in the patent
EPD = 0.042  # no value depends on it
DISTANCE = 10.4  # of the object

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 0.36, 1.883),  # 1
    (0.8, 0.52, None),
    (0.0, 0.03, None),
    (0.0, 0.4, 1.523),
    (0.0, 0.2, None),  # 5
    (6.3219, 1.7181, 1.713),
    (-1.8032, 0.07, None),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.03, None),  # 10
    (0.0, 0.3, 1.523),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),
    (0.0, 0.03, None),
    (0.0, 0.15, None),  # 15
    (2.1798, 1.2, 1.6968),
    (-1.3, 0.26, 1.84666),
    (-6.6799, 0.1, None),
    (0.0, 0.03, None),
    (0.0, 0.3, 1.523),  # 20
    (0.0, 0.509, None),
    (0.0, 0.03, None),
    (0.0, 0.98, 1.53172),
    (0.0, 0.0, None),  # 24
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
out["total_length"] = None  # this program cannot calculate it
print(json.dumps(out))
