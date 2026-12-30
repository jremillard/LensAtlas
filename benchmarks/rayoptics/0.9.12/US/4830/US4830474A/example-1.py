"""Camera lens, 7 elements, 36 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (20.36, 3.27, 1.7725),  # 1
    (125.92, 0.83, None),
    (-62.98, 1.31, 1.62588),
    (20.63, 1.94, None),
    (-40.78, 1.43, 1.57099),  # 5
    (84.88, 2.35, 1.7725),
    (-27.19, 1.77, None),
    (0.0, 2.2, None),
    (19.99, 2.35, 1.834),
    (-102.15, 0.63, None),  # 10
    (-27.45, 1.47, 1.71736),
    (21.62, 1.64, None),
    (-31.01, 2.75, 1.6935),
    (-15.26, 26.73624, None),  # 14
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
