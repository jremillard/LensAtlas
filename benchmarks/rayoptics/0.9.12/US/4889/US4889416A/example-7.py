"""Zoom lens, 10 elements, 20.32 to 30.536 mm, f/2.1 to 3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d19
    1: (18.061, 9.944316),
    2: (2.179, 16.32578),
}


def rows(d6, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (51.318, 1.5, 1.83481),  # 1
        (22.505, 12.034, None),
        (21.453, 3.662, 1.78472),
        (70.06, 0.741, None),
        (-232.134, 2.0, 1.834),  # 5
        (30.666, d6, None),
        (580.397, 2.0, 1.8061),
        (-46.329, 0.389, None),
        (30.806, 1.708, 1.834),
        (78.051, 0.2, None),  # 10
        (16.583, 5.353, 1.7859),
        (-29.458, 1.4, 1.84666),
        (15.949, 5.88, None),
        (32.531, 1.81, 1.7552),
        (12.142, 4.184, None),  # 15
        (20.246, 5.832, 1.834),
        (-46.848, 2.353, None),
        (-63.241, 2.0, 1.76182),
        (439.647, d19, None),  # 19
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
