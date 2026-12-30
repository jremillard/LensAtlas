"""Zoom lens for a projector, 14 elements, 32.36 to 41.75 mm, f/2.3 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d14, d18, d20, d25, d29
    1: (11.5, 15.26, 2.28, 8.08, 0.47, 2.1903),
    2: (6.13, 14.27, 5.88, 7.29, 4.01, 2.1914),
    3: (1.87, 13.08, 9.73, 6.81, 6.11, 2.1849),
}


def rows(d6, d14, d18, d20, d25, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, index."""
    return [
        (125.378, 4.15, 1.83876),  # 1
        (-953.454, 0.15, None),
        (158.633, 2.33, 1.60524),
        (27.61, 11.03, None),
        (-49.632, 1.94, 1.60524),  # 5
        (-4927.091, d6, None),
        (-211.295, 1.68, 1.81185),
        (65.824, 1.99, None),
        (180.771, 5.34, 1.81028),
        (-55.791, 0.34, None),  # 10
        (34.522, 6.26, 1.80354),
        (1696.707, 0.13, None),
        (35.302, 1.68, 1.51805),
        (28.48, d14, None),
        (0.0, 2.12, None),  # 15
        (215.496, 4.71, 1.69948),
        (-21.146, 2.35, 1.83876),
        (-57.864, d18, None),
        (111.531, 1.07, 1.60856),
        (27.862, d20, None),  # 20
        (-16.509, 2.01, 1.70386),
        (70.75, 7.55, 1.48898),
        (-24.602, 0.13, None),
        (-16229.5, 5.96, 1.6612),
        (-37.888, d25, None),  # 25
        (78.18, 6.93, 1.7235),
        (-88.91, 10.07, None),
        (0.0, 32.4, 1.51805),
        (0.0, d29, None),  # 29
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
