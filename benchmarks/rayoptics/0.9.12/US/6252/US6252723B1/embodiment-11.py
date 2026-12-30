"""Endoscope objective with zoom, 7 elements, 1.35 to 2.04 mm, f/6.4 to 11.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 0.067  # no value depends on it

POSITIONS = {  # d11, d13, d21
    1: (0.2, 1.59, 0.022),
    2: (1.54, 0.25, 0.0195),
}


def rows(d11, d13, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.3, 1.883),  # 1
        (0.7564, 0.5, None),
        (0.0, 0.4, 1.52287),
        (0.0, 0.03, None),
        (0.0, 0.62, 1.514),  # 5
        (0.0, 0.05, None),
        (16.9172, 0.6, 1.51633),
        (-1.5139, 0.05, None),
        (5.5489, 0.5, 1.51633),
        (-2.7205, 0.05, None),  # 10
        (0.0, d11, None),
        (-6.239, 0.25, 1.883),
        (2.6147, d13, None),
        (6.1306, 1.1, 1.72916),
        (-1.5473, 0.25, 1.84666),  # 15
        (-3.6654, 0.05, None),
        (6.0286, 0.6288, 1.51633),
        (0.0, 2.9631, None),
        (0.0, 1.5, 1.51633),
        (0.0, 1.0, 1.51633),  # 20
        (0.0, d21, None),  # 21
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
