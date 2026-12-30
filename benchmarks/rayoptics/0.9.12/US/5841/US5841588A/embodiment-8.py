"""Zoom lens, 15 elements, 71.355 to 292 mm, f/4.18 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d22, d26
    1: (2.43382, 2.86307, 51.91294, 24.28169, 42.22227),
    2: (29.30493, 12.73541, 20.98517, 18.466, 65.83371),
    3: (66.98711, 7.5777, 5.48083, 1.44589, 93.38334),
}


def rows(d5, d9, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (237.9442, 2.2, 1.648311),  # 1
        (81.6842, 7.0, 1.49782),
        (-575.1013, 0.4, None),
        (94.1119, 5.3, 1.5168),
        (10132.4596, d5, None),  # 5
        (-150.3205, 1.7, 1.796681),
        (44.9891, 2.0, None),
        (35.2221, 4.6, 1.648311),
        (274.0872, d9, None),
        (-67.7019, 1.5, 1.79631),  # 10
        (47.4777, 1.6, None),
        (60.5925, 4.3, 1.69911),
        (-119.0804, d13, None),
        (3947.462, 2.0, 1.79631),
        (99.9113, 3.6, 1.51835),  # 15
        (-85.2173, 0.8, None),
        (69.4771, 6.3, 1.64),
        (-34.2443, 1.3, 1.80384),
        (-103.0796, 0.8, None),
        (99.5847, 4.1, 1.48749),  # 20
        (-57.1575, 2.0, 1.60342),
        (-168.8056, d22, None),
        (207.1823, 3.0, 1.69911),
        (-70.3425, 3.8, None),
        (-61.8019, 1.5, 1.772789),  # 25
        (34.1859, d26, None),  # 26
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
