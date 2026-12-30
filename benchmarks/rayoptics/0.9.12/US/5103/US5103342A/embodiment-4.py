"""Lithography lens, 1:1, 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (26.64523, 5.233135, 1.62041),  # 1
    (-163.92645, 2.636136, None),
    (-79.94418, 2.93945, 1.52944),
    (19.50754, 2.78028, None),
    (32.21472, 1.466666, 1.51633),  # 5
    (18.4108, 0.388155, None),
    (18.17208, 3.192347, 1.497),
    (71.37663, 3.779585, None),
    (0.0, 2.0, 1.58921),
    (-446.01349, 1.333333, 1.58913),  # 10
    (0.0, 0.399439, None),
    (-88.65313, 2.713863, 1.497),
    (-19.13591, 0.453135, None),
    (-19.56262, 1.466666, 1.51633),
    (-35.45453, 2.305831, None),  # 15
    (-19.39756, 2.273398, 1.52944),
    (74.96778, 2.634602, None),
    (156.28138, 5.036366, 1.62041),
    (-25.61406, 176.682, None),  # 19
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
