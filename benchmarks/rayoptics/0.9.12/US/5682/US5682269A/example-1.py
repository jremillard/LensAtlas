"""Camera lens, 6 elements, 5.75 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.29  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (14.3, 1.0, 1.60311),  # 1
    (2.91, 2.54, None),
    (-22.5, 1.5, 1.6968),
    (-5.32, 1.05, None),
    (0.0, 1.86, None),  # 5
    (-14.51, 2.0, 1.6968),
    (-6.6, 1.82, None),
    (6.1, 1.5, 1.84666),
    (4.36, 0.51, None),
    (37.44, 0.5, 1.84666),  # 10
    (4.81, 3.0, 1.7725),
    (-8.07, 1.0, None),
    (0.0, 4.5, 1.51633),
    (0.0, 1.911691, None),  # 14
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
