"""Camera lens, 7 elements, 100 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 10
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (46.5365, 5.8088, 1.816),  # 1
    (53.2225, 0.3335, None),
    (31.316, 8.3383, 1.816),
    (50.8091, 4.3359, None),
    (182.327, 2.9044, 1.76182),  # 5
    (25.7941, 2.5559, None),
    (39.6304, 7.8127, 1.72),
    (-80.2598, 2.9174, 1.51633),
    (118.9013, 2.3235, None),
    (0.0, 10.8922, None),  # 10
    (447.5011, 8.3328, 1.7725),
    (-212.8122, 3.9982, None),
    (-65.0478, 6.6671, 1.5927),
    (-87.3047, 43.707614, None),  # 14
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
