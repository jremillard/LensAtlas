"""Camera lens, 10 elements, 100 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (412.3, 14.8, 1.6935),  # 1
    (1754.24, 0.4, None),
    (124.08, 7.0, 1.5168),
    (50.79, 23.62, None),
    (116.17, 10.07, 1.5168),  # 5
    (55.77, 16.4, None),
    (401.89, 50.3, 1.8075),
    (-486.7, 10.71, None),
    (194.98, 9.18, 1.8052),
    (343.6, 10.15, None),  # 10
    (539.68, 18.2, 1.7883),
    (-110.7, 0.5, None),
    (-186.42, 7.7, 1.8052),
    (137.97, 7.34, None),
    (-427.68, 4.31, 1.8052),  # 15
    (1516.58, 13.51, 1.7725),
    (-114.41, 0.4, None),
    (1139.17, 13.5, 1.6968),
    (-188.76, 151.8145, None),  # 19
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
