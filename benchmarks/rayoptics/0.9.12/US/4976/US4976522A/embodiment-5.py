"""Endoscope objective with two focal lengths, 2.265 and 3.748 mm, field 80.6 to 43.5 degrees. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.11  # no value depends on it

POSITIONS = {  # d5, d9
    1: (3.154, 0.7),
    2: (0.5, 3.354),
}


def rows(d5, d9):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (-6.2823, 0.8, 1.883),  # 1
        (-3.5704, 0.4, 1.53256),
        (2.173, 0.65, None),
        (0.0, 5.15, 1.8061),
        (0.0, d5, None),  # 5
        (6.0248, 1.3, 1.56873),
        (-8.1683, 0.1, None),
        (0.0, 0.9, 1.56873),
        (-6.6042, d9, None),
        (21.7526, 1.8, 1.53256),  # 10
        (-2.3886, 0.7, 1.84666),
        (-8.7018, 0.15, None),
        (0.0, 0.5, 1.51633),
        (0.0, 3.4526, None),
        (0.0, 1.0, 1.51633),  # 15
        (0.0, 0.0, None),  # 16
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
out["image_height_2"] = None  # this program cannot calculate it
print(json.dumps(out))
