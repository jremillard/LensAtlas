"""Zoom lens for a 35 mm camera, 11 elements, 28.8 to 82.5 mm, f/3.5 to 4.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d17, d21
    1: (0.97, 26.96, 2.82, 40.1955),
    2: (16.1, 11.83, 16.81, 41.3594),
    3: (26.83, 1.1, 36.76, 42.1827),
}


def rows(d3, d9, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, index."""
    return [
        (83.428, 1.5, 1.80518),  # 1
        (59.556, 6.3, 1.816),
        (501.94, d3, None),
        (76.595, 1.2, 1.8205),
        (16.532, 7.38, None),  # 5
        (-187.25, 1.0, 1.63854),
        (41.542, 1.18, None),
        (27.474, 3.3, 1.80518),
        (104.628, d9, None),
        (29.811, 2.99, 1.7545),  # 10
        (813.69, 2.33, None),
        (18.961, 2.8, 1.6968),
        (31.875, 1.45, None),
        (-102.772, 2.91, 1.84666),
        (20.01, 2.2, None),  # 15
        (79.388, 3.3, 1.61293),
        (-25.768, d17, None),
        (84.829, 2.5, 1.66755),
        (-5051.357, 0.79, None),
        (356.278, 1.5, 1.62588),  # 20
        (166.333, d21, None),  # 21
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
