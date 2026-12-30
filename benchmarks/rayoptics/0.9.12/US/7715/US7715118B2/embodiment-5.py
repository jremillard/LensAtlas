"""Camera lens, 9 elements, 30.9 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 37.002837),
    2: (11.48, 37.003433),
    3: (21.97, 37.00434),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (40.394, 3.25, 1.80518),  # 1
        (91.208, 0.1, None),
        (35.023, 1.5, 1.7725),
        (12.842, 17.28, None),
        (29.44, 4.63, 1.7725),  # 5
        (-19.024, 1.4, 1.53172),
        (80.0, 5.33, None),
        (-21.776, 1.72, 1.72825),
        (38.951, 1.21, None),
        (-229.975, 2.95, 1.6968),  # 10
        (-21.674, 0.3, None),
        (49.762, 2.91, 1.7725),
        (-46.233, d13, None),
        (-146.584, 1.5, 1.8044),
        (39.339, 0.98, None),  # 15
        (72.376, 3.25, 1.58144),
        (-45.032, d17, None),  # 17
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
print(json.dumps(out))
