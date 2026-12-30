"""Zoom lens, 11 elements, 70 to 199.9 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d10, d18
    1: (0.88, 46.23, 64.77163),
    2: (10.12, 23.36, 64.74601),
    3: (13.36, 0.5, 64.6074),
}


def rows(d5, d10, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, index."""
    return [
        (60.78, 3.5, 1.837),  # 1
        (35.72, 9.0, 1.554),
        (-1501.55, 0.35, None),
        (37.45, 7.0, 1.485),
        (-807.56, d5, None),  # 5
        (-260.37, 2.0, 1.728),
        (28.81, 4.0, None),
        (-61.32, 1.8, 1.788),
        (21.6, 4.5, 1.854),
        (151.89, d10, None),  # 10
        (50.66, 8.5, 1.492),
        (-27.43, 1.5, 1.849),
        (-66.89, 9.99, None),
        (91.86, 5.0, 1.794),
        (-84.59, 25.25, None),  # 15
        (-29.2, 2.0, 1.86),
        (42.78, 4.0, 1.634),
        (-34.1, d18, None),  # 18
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
