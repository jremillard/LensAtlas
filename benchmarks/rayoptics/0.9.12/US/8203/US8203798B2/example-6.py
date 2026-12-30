"""Endoscope objective with focusing, 5 elements, 1.68 mm, f/7.78. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 7
EPD = 0.082  # no value depends on it

POSITIONS = {  # d4, d6
    1: (0.28, 0.91),
    2: (0.67, 0.52),
}


def rows(d4, d6):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (17.836, 0.45, 1.88814),  # 1
        (1.061, 0.71, None),
        (0.0, 0.3, 1.51564),
        (0.0, d4, None),
        (1.423, 0.46, 1.59911),  # 5
        (1.676, d6, None),
        (0.0, 0.24, None),
        (7.8, 0.94, 1.77621),
        (-3.339, 1.18, None),
        (3.041, 1.51, 1.48915),  # 10
        (-2.041, 0.39, 1.9343),
        (-5.339, 0.58, None),
        (0.0, 0.4, 1.52498),
        (0.0, 1.42, None),
        (0.0, 0.8, 1.51825),  # 15
        (0.0, 0.65, 1.50801),  # 16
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
