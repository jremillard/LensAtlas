"""Camera lens, 9 elements, 100 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (61.8532, 7.5747, 1.6968),  # 1
    (532.6931, 0.1667, None),
    (41.0347, 14.3074, 1.72916),
    (67.1244, 1.5356, None),
    (107.3643, 3.7992, 1.7552),  # 5
    (26.5468, 11.111, None),
    (0.0, 8.4444, None),
    (-40.6335, 2.1034, 1.59551),
    (-196.7001, 1.2222, None),
    (-210.213, 6.5243, 1.7725),  # 10
    (-75.2851, 0.1667, None),
    (94.4283, 4.4446, 1.7725),
    (-145.0659, 1.1446, None),
    (-1186.8929, 1.3334, 1.51112),
    (59.0557, 1.5361, None),  # 15
    (122.7515, 2.9908, 1.5927),
    (83.3012, 2.2733, None),
    (106.2897, 8.9957, 1.62041),
    (-103.6011, 43.496248, None),  # 19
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
