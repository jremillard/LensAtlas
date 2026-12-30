"""Zoom lens, embodiment 2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d13
    1: (15.481, 9.2),
    2: (3.2, 70.23),
}


def rows(d7, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (14.853, 1.4, 1.60342),  # 1
        (24.277, 2.18, None),
        (-17.06, 5.5, 1.8045),
        (17.06, 3.0, 1.56883),
        (-17.06, 0.1, None),  # 5
        (27.691, 2.53, 1.5168),
        (-27.691, d7, None),
        (-35.692, 2.33, 1.62004),
        (-16.109, 2.36, None),
        (-16.109, 1.0, 1.713),  # 10
        (-90.342, 3.33, None),
        (-13.885, 1.2, 1.5168),
        (-34.484, d13, None),  # 13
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


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
print(json.dumps(out))
