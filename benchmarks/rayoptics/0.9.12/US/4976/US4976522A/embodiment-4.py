"""Endoscope objective with two focal lengths, 2.265 and 3.672 mm, field 85 to 45.8 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.11  # no value depends on it

POSITIONS = {  # d4, d8
    1: (3.06, 0.7),
    2: (0.5, 3.26),
}


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (0.0, 0.6, 1.883),  # 1
        (3.447, 0.55, None),
        (0.0, 5.15, 1.8061),
        (0.0, d4, None),
        (7.259, 1.3, 1.56873),  # 5
        (-7.259, 0.1, None),
        (0.0, 0.9, 1.56873),
        (-6.163, d8, None),
        (12.639, 1.8, 1.51633),
        (-2.598, 0.7, 1.84666),  # 10
        (-8.314, 0.15, None),
        (0.0, 0.5, 1.51633),
        (0.0, 2.76, None),
        (0.0, 1.0, 1.51633),
        (0.0, 0.0, None),  # 15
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
out["image_height_1"] = None  # this program cannot calculate it
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))
