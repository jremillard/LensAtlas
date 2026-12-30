"""Zoom projection lens, 11 elements, 62.4 to 100 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d15, d21, d23
    1: (0.66, 14.9, 31.9, -0.01052152),
    2: (11.53, 12.69, 23.25, 0.05964887),
    3: (22.4, 13.94, 11.12, 0.07899153),
}


def rows(d5, d15, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (20.66, 1.89, 1.6195),  # 1
        (38.49, 0.44, None),
        (-366.98, 1.68, 1.713),
        (28.81, 0.59, None),
        (0.0, d5, None),  # 5
        (23.94, 6.16, 1.4931),
        (-83.35, 0.77, None),
        (28.37, 3.71, 1.4931),
        (215.76, 0.44, None),
        (25.52, 3.08, 1.4931),  # 10
        (103.54, 1.84, None),
        (-46.35, 5.45, 1.85),
        (20.32, 3.74, None),
        (49.2, 3.63, 1.6195),
        (-64.09, d15, None),  # 15
        (-18.76, 1.32, 1.7725),
        (206.65, 1.21, None),
        (-109.93, 3.63, 1.6129),
        (-67.29, 0.55, None),
        (83.23, 6.82, 1.6129),  # 20
        (-49.43, d21, None),
        (0.0, 3.3, 1.5168),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
