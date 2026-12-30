"""Camera lens, 6 elements, 6 mm, f/2.83. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.3  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (7.74, 1.0, 1.60311),  # 1
    (2.93, 1.99, None),
    (-21.25, 0.8, 1.6968),
    (-6.08, 1.0, None),
    (0.0, 2.0, None),  # 5
    (-8.13, 2.0, 1.6968),
    (-5.18, 1.48, None),
    (20.64, 1.5, 1.84666),
    (5.23, 0.5, None),
    (7.09, 0.5, 1.84666),  # 10
    (5.53, 3.0, 1.7725),
    (-8.36, 1.0, None),
    (0.0, 4.5, 1.51633),
    (0.0, 2.92734, None),  # 14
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
