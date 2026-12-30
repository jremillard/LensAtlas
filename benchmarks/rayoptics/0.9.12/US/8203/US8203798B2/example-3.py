"""Endoscope objective with focusing, 9 elements, 1.3 mm, f/7.65. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 546.074  # nm
STOP = 12
EPD = 0.064  # no value depends on it

POSITIONS = {  # d12, d14
    1: (0.86, 0.34),
    2: (0.76, 0.44),
}


def rows(d12, d14):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.32, 1.88814),  # 1
        (0.995, 0.51, None),
        (0.0, 0.3, 1.51825),
        (0.0, 0.96, None),
        (9.465, 0.52, 1.77621),  # 5
        (-0.9, 0.66, 1.85504),
        (-1.411, 0.08, None),
        (-1.362, 0.32, 1.74435),
        (-2.248, 0.02, None),
        (0.917, 0.28, 1.85504),  # 10
        (0.715, 0.35, None),
        (0.0, d12, None),
        (4.535, 0.77, 1.48915),
        (-1.59, d14, None),
        (-22.772, 0.32, 1.93429),  # 15
        (2.302, 1.45, 1.48915),
        (-2.273, 0.19, None),
        (-1.834, 0.24, 1.70442),
        (-2.414, 0.15, None),
        (0.0, 0.3, 1.52498),  # 20
        (0.0, 0.13, None),
        (0.0, 0.75, 1.51825),
        (0.0, 0.5, 1.50801),  # 23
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
