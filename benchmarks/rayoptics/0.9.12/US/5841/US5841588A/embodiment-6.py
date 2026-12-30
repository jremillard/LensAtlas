"""Zoom lens, 15 elements, 71.4 to 292 mm, f/4.2 to 5.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d9, d13, d22, d26
    1: (2.26707, 3.18533, 51.70377, 25.0238, 42.27122),
    2: (29.11073, 13.05253, 20.79218, 19.22452, 65.86573),
    3: (66.78655, 7.91966, 5.25307, 2.22069, 93.3903),
}


def rows(d5, d9, d13, d22, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, index."""
    return [
        (217.7078, 2.2, 1.8061),  # 1
        (90.905, 6.8, 1.49782),
        (-474.4389, 0.4, None),
        (89.7631, 5.8, 1.5168),
        (-9349.9556, d5, None),  # 5
        (-155.3731, 1.7, 1.796681),
        (45.1775, 2.0, None),
        (35.3655, 4.6, 1.648311),
        (257.2371, d9, None),
        (-64.8092, 1.5, 1.79631),  # 10
        (48.316, 1.6, None),
        (61.1563, 4.3, 1.69911),
        (-113.245, d13, None),
        (-312.7995, 2.0, 1.79631),
        (217.5946, 3.6, 1.5168),  # 15
        (-72.0826, 0.8, None),
        (74.3, 6.0, 1.64),
        (-34.8329, 1.3, 1.80384),
        (-106.56, 0.8, None),
        (94.8233, 4.1, 1.64),  # 20
        (-78.2658, 2.0, 1.80384),
        (-329.8677, d22, None),
        (199.3341, 3.0, 1.69911),
        (-71.7671, 3.8, None),
        (-63.1707, 1.5, 1.772789),  # 25
        (33.8745, d26, None),  # 26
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
