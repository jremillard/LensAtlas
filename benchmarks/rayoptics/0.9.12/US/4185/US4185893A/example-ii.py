"""Zoom lens, 9 elements, 26 to 31 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d8, d18
    1: (6.4, 36.784),
    2: (1.5341, 41.491),
}


def rows(d8, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (90.728, 3.4, 1.56873),  # 1
        (-2811.257, 0.1, None),
        (65.898, 1.5, 1.804),
        (15.89, 5.18, None),
        (73.486, 1.4, 1.804),  # 5
        (27.49, 6.84, None),
        (25.726, 2.4, 1.80518),
        (40.61, d8, None),
        (38.361, 8.55, 1.72342),
        (-77.574, 2.0, None),  # 10
        (22.047, 2.86, 1.804),
        (109.428, 1.53, None),
        (-48.177, 5.53, 1.84666),
        (20.603, 1.94, None),
        (-193.273, 2.41, 1.64),  # 15
        (-23.453, 0.1, None),
        (-5771.737, 2.1, 1.51821),
        (-33.615, d18, None),  # 18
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
