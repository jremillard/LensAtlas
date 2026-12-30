"""Zoom lens, 8 elements, 41 to 58.2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d16
    1: (21.78, 37.682843),
    2: (1.33, 46.795197),
}


def rows(d6, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, index."""
    return [
        (1430.844, 3.42, 1.6825),  # 1
        (-78.0, 0.18, None),
        (-90.88, 1.46, 1.83481),
        (27.915, 4.91, None),
        (33.881, 3.48, 1.69895),  # 5
        (107.95, d6, None),
        (57.855, 3.23, 1.816),
        (-212.5, 2.11, None),
        (23.205, 2.84, 1.81554),
        (34.5, 0.1, None),  # 10
        (19.35, 3.54, 1.64),
        (38.667, 1.38, None),
        (60.35, 1.3, 1.84666),
        (14.4, 8.84, None),
        (-13639.246, 3.96, 1.883),  # 15
        (-56.177, d16, None),  # 16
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
