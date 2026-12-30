"""Zoom lens, 14 elements, 100 to 256.6 mm, f/4.5 to 5.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d10, d22, d27
    1: (113.34, 3.02, 114.514028),
    2: (33.01, 44.18, 132.187405),
    3: (9.48, 73.96, 144.954261),
}


def rows(d10, d22, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (410.83, 10.38, 1.60311),  # 1
        (428129.31, 0.41, None),
        (197.61, 5.28, 1.804),
        (61.25, 22.91, None),
        (703.84, 12.29, 1.63636),  # 5
        (-165.6, 2.12, None),
        (-147.03, 3.86, 1.816),
        (243.74, 3.95, None),
        (99.78, 7.67, 1.84666),
        (172.28, d10, None),  # 10
        (125.9, 14.67, 1.7725),
        (1004.63, 6.74, None),
        (83.73, 11.39, 1.713),
        (246.96, 0.39, None),
        (75.42, 9.21, 1.60311),  # 15
        (159.97, 3.35, None),
        (1359.46, 7.67, 1.84666),
        (53.51, 7.87, None),
        (229.88, 14.77, 1.7495),
        (-158.7, 0.47, None),  # 20
        (3127.8, 6.26, 1.60342),
        (0.0, d22, None),
        (513.73, 5.96, 1.5927),
        (-136.52, 4.61, 1.7859),
        (167.57, 21.82, None),  # 25
        (232.93, 6.02, 1.6398),
        (3087.68, d27, None),  # 27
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
