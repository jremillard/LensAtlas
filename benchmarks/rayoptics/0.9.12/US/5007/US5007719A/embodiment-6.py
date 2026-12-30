"""Zoom lens, 15 elements, 18.424 to 28.256 mm, f/3.45 to 5.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1
EPD = 0.92  # no value depends on it

POSITIONS = {  # d5, d7, d11, d18, d28
    1: (0.897, 0.75, 2.509, 5.263, 7.748762),
    2: (2.157, 1.5, 0.5, 5.263, 7.748583),
    3: (0.655, 0.75, 7.414, 0.6, 7.748908),
    4: (1.915, 1.5, 5.405, 0.6, 7.748512),
}


def rows(d5, d7, d11, d18, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, None),  # 1
        (0.0, 1.0, 1.51633),
        (0.0, 3.5, None),
        (0.0, 1.0, 1.51633),
        (0.0, d5, None),  # 5
        (23.9554, 1.9496, 1.51633),
        (-17.648, d7, None),
        (-9.8618, 1.5, 1.57845),
        (14.7709, 3.224, None),
        (53.2658, 3.0, 1.58913),  # 10
        (-11.0619, d11, None),
        (0.0, 5.3631, 1.54869),
        (0.0, 0.4, None),
        (0.0, 1.1, 1.84666),
        (-18.0, 0.5, 1.816),  # 15
        (20.4345, 1.5, None),
        (-20.6834, 1.0, 1.816),
        (262.0301, d18, None),
        (0.0, 2.0, 1.72916),
        (-22.4171, 0.24, None),  # 20
        (25.2778, 4.0, 1.6968),
        (-12.2403, 1.0, 1.69895),
        (-130.2862, 0.24, None),
        (16.2935, 3.5404, 1.72916),
        (0.0, 1.164, 1.863),  # 25
        (24.3054, 2.244, None),
        (0.0, 8.9583, 1.54869),
        (0.0, d28, None),  # 28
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
