"""Zoom lens, 14 elements, 51.64 to 108.44 mm, f/3.65 to 4.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 1.0  # no value depends on it

POSITIONS = {  # d9, d21, d24
    1: (53.078, 3.2048, 61.775401),
    2: (2.9739, 41.2939, 72.265624),
}


def rows(d9, d21, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, index."""
    return [
        (65.1249, 3.0, 1.805),  # 1
        (39.8395, 8.3963, None),
        (84.2402, 3.0, 1.805),
        (42.533, 11.5874, None),
        (-242.2514, 3.0, 1.73059),  # 5
        (103.9802, 4.2821, 1.805),
        (424.1088, 0.1, None),
        (58.903, 5.5391, 1.805),
        (134.3582, d9, None),
        (88.6014, 4.4444, 1.497),  # 10
        (-101.0786, 0.1, None),
        (41.4368, 14.1381, 1.805),
        (-18.9028, 1.4, 1.80463),
        (24.5736, 6.0238, 1.497),
        (-172.5263, 2.7, None),  # 15
        (0.0, 2.0, None),
        (-55.2122, 3.8303, 1.64685),
        (-25.1686, 10.9367, 1.74861),
        (57.4286, 1.4218, None),
        (-395.8947, 3.1534, 1.805),  # 20
        (-39.1332, d21, None),
        (-33.6172, 2.0, 1.56475),
        (-115.6218, 6.4529, 1.72422),
        (-38.1345, d24, None),  # 24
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
print(json.dumps(out))
