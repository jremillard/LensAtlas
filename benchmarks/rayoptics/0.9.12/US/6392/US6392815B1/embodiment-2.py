"""Zoom lens, 10 elements, 2.28 to 5.81 mm, f/1.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 0.11  # no value depends on it

POSITIONS = {  # d6, d14, d23
    1: (18.29, 1.0, 4.652956),
    2: (2.0, 11.88, 4.652893),
}


def rows(d6, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (46.385, 1.0, 1.755),  # 1
        (9.683, 4.56, None),
        (-117.053, 2.0, 1.84665),
        (-25.081, 0.1, None),
        (-46.003, 1.0, 1.804),  # 5
        (15.553, d6, None),
        (39.437, 1.97, 1.84665),
        (-17.4, 3.43, None),
        (-7.425, 2.45, 1.76182),
        (19.514, 0.75, None),  # 10
        (-57.725, 2.05, 1.62041),
        (-10.85, 0.1, None),
        (29.236, 3.1, 1.71299),
        (-11.459, d14, None),
        (0.0, 2.0, None),  # 15
        (-8.41, 4.9, 1.80517),
        (17.927, 0.16, None),
        (29.364, 1.97, 1.804),
        (-11.492, 0.1, None),
        (11.398, 1.92, 1.755),  # 20
        (-43.821, 1.0, None),
        (0.0, 3.76, 1.51633),
        (0.0, d23, None),  # 23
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
