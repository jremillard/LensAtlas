"""Zoom lens, 22 elements, 72.53 to 194.97 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d9, d16, d21, d41
    1: (0.45, 11.28, 30.85, 6.11, 52.524605),
    2: (11.63, 12.97, 23.88, 0.2, 52.52507),
    3: (21.63, 26.71, 0.15, 0.2, 52.498931),
}


def rows(d6, d9, d16, d21, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (113.707, 2.8, 1.7618),  # 1
        (69.528, 0.43, None),
        (69.049, 12.74, 1.497),
        (-308.469, 0.1, None),
        (73.095, 7.94, 1.497),  # 5
        (392.342, d6, None),
        (979.779, 2.96, 1.80809),
        (-254.05, 1.4, 1.6516),
        (87.091, d9, None),
        (153.16, 1.4, 1.72825),  # 10
        (36.92, 4.88, None),
        (-130.193, 1.4, 1.48749),
        (38.438, 5.24, 1.84666),
        (960.814, 2.88, None),
        (-52.962, 1.4, 1.726),  # 15
        (-1060.876, d16, None),
        (6450.021, 2.5, 1.81554),
        (-154.954, 0.15, None),
        (139.424, 6.11, 1.497),
        (-46.016, 1.45, 1.801),  # 20
        (-124.015, d21, None),
        (51.975, 3.56, 1.84666),
        (138.077, 1.5, None),
        (0.0, 8.6, None),
        (40.516, 3.14, 1.788),  # 25
        (74.677, 0.0, None),
        (74.675, 1.0, 1.80809),
        (21.524, 0.0, None),
        (21.394, 7.5, 1.58913),
        (-195.49, 2.78, None),  # 30
        (386.103, 1.4, 1.801),
        (43.907, 2.09, None),
        (-264.153, 1.4, 1.58875),
        (22.28, 4.0, 1.84666),
        (32.432, 4.15, None),  # 35
        (62.047, 11.62, 1.60323),
        (-21.742, 0.18, None),
        (-21.336, 1.2, 1.83481),
        (-88.906, 8.51, None),
        (71.082, 5.5, 1.726),  # 40
        (-1405.961, d41, None),  # 41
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
