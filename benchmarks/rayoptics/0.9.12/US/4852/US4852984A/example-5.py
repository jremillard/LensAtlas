"""Camera lens, 10 elements, 100 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (140.82, 8.95, 1.618),  # 1
    (-861.97, 0.18, None),
    (107.84, 6.64, 1.713),
    (315.7, 0.18, None),
    (57.86, 14.63, 1.7725),  # 5
    (479.16, 0.61, None),
    (869.28, 2.44, 1.7552),
    (47.09, 10.21, None),
    (-168.24, 4.88, 1.84666),
    (-78.24, 2.44, 1.57957),  # 10
    (51.08, 26.44, None),
    (-40.54, 2.44, 1.80518),
    (-673.57, 9.76, 1.83481),
    (-53.79, 0.18, None),
    (4222.89, 5.29, 1.7725),  # 15
    (-82.79, 0.18, None),
    (66.05, 5.05, 1.618),
    (218.3, 52.049849, None),  # 18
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
