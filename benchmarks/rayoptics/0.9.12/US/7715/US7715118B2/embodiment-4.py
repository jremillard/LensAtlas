"""Camera lens, 9 elements, 34.43 mm, f/2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d13, d17
    1: (1.0, 37.007525),
    2: (13.31, 37.007123),
    3: (25.63, 37.009228),
}


def rows(d13, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (29.104, 2.9, 1.80518),  # 1
        (46.173, 0.26, None),
        (26.891, 1.6, 1.744),
        (11.58, 13.56, None),
        (45.822, 5.27, 1.7725),  # 5
        (-14.791, 1.3, 1.54814),
        (295.333, 8.33, None),
        (-25.168, 1.2, 1.74077),
        (52.842, 1.43, None),
        (-61.557, 2.82, 1.6516),  # 10
        (-20.881, 0.21, None),
        (51.98, 3.35, 1.741),
        (-37.779, d13, None),
        (232.315, 1.39, 1.7725),
        (34.13, 0.72, None),  # 15
        (53.207, 2.58, 1.54814),
        (-122.135, d17, None),  # 17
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
print(json.dumps(out))
