"""Camera lens with rear attachment, 8 elements, 148.8 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (36.242, 7.75, 1.62299),  # 1
    (67.482, 0.25, None),
    (40.812, 6.75, 1.6935),
    (67.275, 3.06, None),
    (-183.915, 2.5, 1.64769),  # 5
    (30.195, 5.75, None),
    (91.52, 6.75, 1.7725),
    (-38.475, 2.5, 1.53172),
    (-221.272, 3.625, None),
    (0.0, 5.622, None),  # 10
    (-171.932, 4.3, 1.48749),
    (-35.03, 3.02, None),
    (-34.99, 2.197, 1.7725),
    (334.562, 0.23, None),
    (174.477, 2.813, 1.80518),  # 15
    (-367.497, 83.25409, None),  # 16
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
