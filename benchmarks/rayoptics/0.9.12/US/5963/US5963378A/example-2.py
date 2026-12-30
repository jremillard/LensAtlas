"""Zoom lens, 14 elements, 1 to 12.05 mm, f/1.65 to 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 0.05  # no value depends on it

POSITIONS = {  # d6, d12, d20, d30
    1: (0.29, 5.7, 1.82, 0.835954),
    2: (4.5, 1.49, 1.07, 1.58522),
    3: (5.68, 0.3, 1.83, 0.829135),
}


def rows(d6, d12, d20, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, index."""
    return [
        (30.571, 0.36, 1.805181),  # 1
        (7.287, 0.4, None),
        (12.246, 1.0, 1.696797),
        (-32.68, 0.04, None),
        (5.945, 1.1, 1.696797),  # 5
        (-1305.78, d6, None),
        (8.578, 0.16, 1.882997),
        (1.772, 0.68, None),
        (-2.647, 0.14, 1.696797),
        (3.033, 0.2, None),  # 10
        (3.638, 0.46, 1.846659),
        (-17.452, d12, None),
        (0.0, 0.3, None),
        (-14.24, 0.14, 1.603112),
        (4.595, 0.26, None),  # 15
        (-9.032, 0.4, 1.60342),
        (-4.333, 0.6, None),
        (4.101, 1.14, 1.60342),
        (-2.568, 0.18, 1.785896),
        (-9.589, d20, None),  # 20
        (-11.91, 0.5, 1.51633),
        (-4.499, 0.03, None),
        (11.43, 0.18, 1.805181),
        (2.474, 1.04, 1.48749),
        (-22.902, 0.03, None),  # 25
        (4.228, 0.68, 1.48749),
        (-10.421, 0.8, None),
        (0.0, 0.5, 1.51633),
        (0.0, 4.0, 1.60342),
        (0.0, d30, None),  # 30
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
