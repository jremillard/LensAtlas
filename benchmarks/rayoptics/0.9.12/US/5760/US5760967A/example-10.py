"""Zoom lens, 22 elements, 9.5 to 133 mm, f/1.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21
EPD = 0.47  # no value depends on it

POSITIONS = {  # d10, d17, d20, d41
    1: (4.04, 50.76, 4.0, 10.019564),
    2: (35.82, 14.61, 8.37, 10.025219),
    3: (55.42, 2.21, 1.17, 10.01997),
}


def rows(d10, d17, d20, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (-195.633, 2.5, 1.81264),  # 1
        (265.594, 9.45, None),
        (-426.292, 9.71, 1.43496),
        (-111.834, 11.06, None),
        (204.485, 13.84, 1.49845),  # 5
        (-138.386, 0.15, None),
        (93.703, 9.2, 1.49845),
        (423.556, 0.5, None),
        (58.185, 6.91, 1.69979),
        (87.331, d10, None),  # 10
        (80.391, 1.0, 1.82017),
        (18.692, 4.14, None),
        (-238.72, 0.8, 1.80811),
        (145.498, 3.87, None),
        (-20.408, 0.8, 1.77621),  # 15
        (31.768, 4.59, 1.85501),
        (-47.214, d17, None),
        (-28.33, 0.9, 1.77621),
        (35.471, 4.05, 1.81265),
        (-443.149, d20, None),  # 20
        (0.0, 1.83, None),
        (255.001, 5.26, 1.67),
        (-32.996, 0.1, None),
        (74.089, 6.99, 1.51678),
        (-25.634, 1.4, 1.82017),  # 25
        (-321.971, 0.1, None),
        (50.076, 7.25, 1.58482),
        (-29.928, 1.5, 1.82017),
        (133.074, 14.6, None),
        (296.818, 6.78, 1.51825),  # 30
        (-34.609, 0.15, None),
        (-198.343, 1.5, 1.83932),
        (32.919, 6.67, 1.48915),
        (-107.263, 0.15, None),
        (72.631, 8.42, 1.51825),  # 35
        (-26.857, 1.4, 1.83932),
        (-101.491, 0.15, None),
        (69.958, 6.28, 1.48915),
        (-56.304, 3.4, None),
        (0.0, 55.5, 1.51825),  # 40
        (0.0, d41, None),  # 41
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
