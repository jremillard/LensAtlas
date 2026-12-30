"""Camera lens, 8 elements, 5.4 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.27  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (19.996, 0.8, 1.80235),  # 1
    (4.54, 1.8, None),
    (29.695, 1.8, 1.71736),
    (-14.523, 0.2, None),
    (-26.075, 1.0, 1.7725),  # 5
    (21.03, 4.6, None),
    (-18.988, 2.0, 1.51742),
    (-6.298, 2.0, None),
    (0.0, 2.0, None),
    (-5.641, 2.5, 1.785),  # 10
    (-6.198, 0.2, None),
    (8.734, 2.3, 1.785),
    (-27.089, 0.7, None),
    (-8.736, 1.5, 1.84666),
    (12.261, 0.8, None),  # 15
    (370.62, 2.5, 1.7725),
    (-8.18, 1.0, None),
    (0.0, 4.2, 1.51633),
    (0.0, 6.901156, None),  # 19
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
