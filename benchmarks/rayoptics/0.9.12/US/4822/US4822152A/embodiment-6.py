"""Zoom lens, 12 elements, 39.945 to 102.429 mm, f/4.66 to 6.38. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d12, d21, d25
    1: (1.901, 12.304, 19.528, 11.050312),
    2: (7.433, 6.773, 10.884, 28.094672),
    3: (11.404, 2.801, 2.394, 56.841648),
}


def rows(d6, d12, d21, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (348.7083, 1.5, 1.84666),  # 1
        (49.8456, 0.88, None),
        (101.849, 3.57, 1.6968),
        (-205.083, 0.2, None),
        (27.8469, 4.5, 1.53358),  # 5
        (-712.6568, d6, None),
        (-90.3467, 1.3, 1.7725),
        (14.7553, 0.655, None),
        (15.6373, 2.85, 1.80518),
        (69.0344, 1.4101, None),  # 10
        (-67.435, 1.3, 1.72916),
        (164.8495, d12, None),
        (0.0, 1.9126, None),
        (-490.4177, 2.5985, 1.6393),
        (-27.808, 0.1624, None),  # 15
        (18.8801, 3.432, 1.56873),
        (-57.4396, 1.15, None),
        (-24.3014, 1.6178, 1.80518),
        (32.9383, 2.3623, None),
        (381.4716, 3.2322, 1.56444),  # 20
        (-18.6397, d21, None),
        (-55.1813, 3.65, 1.7847),
        (-22.3069, 2.6559, None),
        (-18.0126, 1.6014, 1.795),
        (421.6795, d25, None),  # 25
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
