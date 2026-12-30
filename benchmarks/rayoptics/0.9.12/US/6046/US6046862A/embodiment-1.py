"""Zoom lens, 10 elements, 10 to 27.97 mm, f/2.5 to 2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.5  # no value depends on it

POSITIONS = {  # d5, d11, d12, d20
    1: (0.737, 15.268, 3.645, 12.45834),
    2: (12.003, 4.006, 2.526, 13.572),
}


def rows(d5, d11, d12, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (40.374, 1.44, 1.80518),  # 1
        (22.493, 5.53, 1.5168),
        (281.246, 0.18, None),
        (20.02, 4.01, 1.6968),
        (52.841, d5, None),  # 5
        (42.684, 1.12, 1.7725),
        (6.748, 3.06, None),
        (-34.532, 0.96, 1.7725),
        (26.036, 0.18, None),
        (13.229, 2.47, 1.84666),  # 10
        (73.189, d11, None),
        (0.0, d12, None),
        (-448.124, 2.0, 1.834),
        (-18.789, 0.18, None),
        (10.149, 3.16, 1.6968),  # 15
        (-61.568, 0.18, None),
        (-28.96, 4.33, 1.84666),
        (9.488, 0.79, None),
        (57.872, 2.35, 1.72),
        (-17.112, d20, None),  # 20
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
