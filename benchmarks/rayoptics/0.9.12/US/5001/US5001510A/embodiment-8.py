"""Camera lens, 6 elements, 38.915 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

ROWS = [  # radius (0 is flat), thickness, index
    (0.0, 2.5, 1.51633),  # 1
    (0.0, 2.0, None),
    (0.0, 2.8, 1.51633),
    (0.0, 5.2, None),
    (471.2135, 3.69, 1.72),  # 5
    (-139.1864, 0.15, None),
    (43.7508, 2.47, 1.62041),
    (15.347, 21.01, None),
    (32.2817, 10.8, 1.8044),
    (-45.5042, 0.51, None),  # 10
    (0.0, 2.69, None),
    (-24.6471, 1.96, 1.78472),
    (37.5067, 2.05, None),
    (-24.1233, 2.94, 1.62041),
    (-17.8994, 0.6, None),  # 15
    (182.0581, 3.46, 1.61272),
    (-26.4501, 12.9, None),
    (0.0, 2.0, 1.51633),
    (0.0, 47.15015, None),  # 19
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
