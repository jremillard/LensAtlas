"""Camera lens, 7 elements, 1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (4.01, 0.24, 1.7725),  # 1
    (2.053, 0.49, None),
    (3.413, 0.7, 1.80517),
    (-31.731, 0.03, None),
    (2.289, 0.16, 1.7725),  # 5
    (0.891, 0.91, None),
    (0.0, 0.52, None),
    (-2.478, 0.89, 1.71299),
    (-1.882, 0.31, None),
    (0.0, 0.72, None),  # 10
    (47.662, 0.21, 1.80517),
    (1.633, 0.94, 1.71299),
    (-3.235, 0.03, None),
    (2.518, 0.62, 1.7725),
    (-101.693, 0.0, None),  # 15
    (0.0, 0.81, 1.51632),
    (0.0, 1.32, None),  # 17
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
