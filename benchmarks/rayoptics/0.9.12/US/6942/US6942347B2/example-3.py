"""Zoom projection lens for three panels, 28.7-37.3 mm, F/1.7-2, table 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d12, d14, d17, d22
    1: (12.36, 2.13, 4.04, 6.03, 0.5),
    2: (5.73, 1.56, 4.78, 6.52, 6.47),
    3: (0.73, 1.25, 5.66, 6.29, 11.12),
}


def rows(d8, d12, d14, d17, d22):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (167.569, 4.06, 1.51633),  # 1
        (-125.839, 0.2, None),
        (91.825, 1.6, 1.51633),
        (26.308, 7.95, None),
        (-40.756, 1.35, 1.51633),  # 5
        (40.755, 7.38, None),
        (87.606, 2.62, 1.834),
        (-444.927, d8, None),
        (61.367, 3.9, 1.8061),
        (-73.758, 1.0, None),  # 10
        (-41.435, 1.1, 1.84666),
        (-83.791, d12, None),
        (43.75, 6.08, 1.6968),
        (-79.634, d14, None),
        (0.0, 3.64, None),  # 15
        (-156.812, 0.95, 1.51742),
        (23.088, d17, None),
        (-18.035, 1.2, 1.78472),
        (37.206, 6.23, 1.65844),
        (-23.156, 0.2, None),  # 20
        (-120.966, 2.82, 1.834),
        (-40.07, d22, None),
        (51.806, 4.62, 1.79952),
        (-3785.017, 3.0, None),
        (0.0, 35.0, 1.51633),  # 25
        (0.0, 0.2, None),
        (91.42, 2.0, 1.834),
        (0.0, 5.821661, None),  # 28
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
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
