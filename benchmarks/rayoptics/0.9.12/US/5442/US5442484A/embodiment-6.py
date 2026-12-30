"""Projection television lens with gap for a mirror, 24 mm F/4.5, embodiment 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 9
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (133.71183, 12.0, 1.6998),  # 1
    (897.73287, 0.2, None),
    (131.74787, 3.0, 1.61686),
    (33.61126, 11.25, None),
    (121.1311, 3.0, 1.64129),  # 5
    (32.31767, 55.49, None),
    (148.79356, 10.0, 1.81264),
    (-96.99648, 1.0, None),
    (0.0, 35.81, None),
    (-73.31168, 3.03, 1.81264),  # 10
    (39.37385, 18.0, 1.73234),
    (-61.2833, 0.2, None),
    (297.62443, 6.07, 1.6998),
    (-170.03076, 0.2, None),
    (87.18402, 7.64, 1.6998),  # 15
    (0.0, 5.0, None),
    (0.0, 51.0, 1.51872),
    (0.0, 10.99914, None),  # 18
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
