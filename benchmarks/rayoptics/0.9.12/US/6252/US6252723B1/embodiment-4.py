"""Endoscope objective with zoom, 11 elements, 1.87 to 2.46 mm, f/8.4 to 17.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.094  # no value depends on it

POSITIONS = {  # d14, d17, d27
    1: (0.3, 3.08339, -0.0818),
    2: (3.08339, 0.3, -0.0321),
}


def rows(d14, d17, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.4, 1.883),  # 1
        (0.8962, 0.5558, None),
        (0.0, 0.62, 1.51633),
        (0.0, 0.03, None),
        (0.0, 0.4, 1.51633),  # 5
        (0.0, 0.05, None),
        (1.748, 0.6384, 1.85026),
        (1.1023, 1.3177, 1.51633),
        (-2.2516, 0.05, None),
        (5.0089, 0.2999, 1.816),  # 10
        (1.7427, 0.9, 1.51633),
        (-4.2864, 0.05, None),
        (6.178, 0.5, 1.51633),
        (20.6106, d14, None),
        (0.0, 0.1, None),  # 15
        (-4.7731, 0.3, 1.883),
        (2.2863, d17, None),
        (8.4983, 0.9, 1.54072),
        (-4.1683, 0.05, None),
        (5.0624, 0.8, 1.51633),  # 20
        (26.561, 0.05, None),
        (2.8523, 1.7156, 1.51633),
        (-4.2658, 0.458, 1.84666),
        (3.6816, 3.1035, None),
        (0.0, 2.0, 1.51633),  # 25
        (0.0, 0.7, 1.51633),
        (0.0, d27, None),  # 27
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
