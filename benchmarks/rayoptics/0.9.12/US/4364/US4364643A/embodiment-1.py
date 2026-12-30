"""Camera lens, 7 elements, 1 mm, f/1.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 6
EPD = 0.05  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.84846, 0.11815, 1.7725),  # 1
    (6.16873, 0.00291, None),
    (0.56128, 0.08827, 1.7725),
    (0.88343, 0.03832, None),
    (1.70294, 0.04842, 1.62588),  # 5
    (0.35417, 0.32347, None),
    (-0.3635, 0.03293, 1.80518),
    (0.0, 0.14446, 1.7725),
    (-0.59484, 0.00291, None),
    (-3.1515, 0.10072, 1.883),  # 10
    (-0.71025, 0.00291, None),
    (2.09424, 0.06198, 1.7725),
    (-5.3854, 0.705609, None),  # 13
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
