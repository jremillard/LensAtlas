"""US11106022B2/example-2: zoom lens, 31 elements, 20.018 to 775.708 mm, f/3.98 to 7.43. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, d8, d15, d18, d57
    1: (20.018, 3.98, 4.987, 69.279, 99.252, 0.994002),
    2: (398.952, 4.39, 94.242, 34.484, 44.793, 0.993347),
    3: (775.708, 7.43, 94.95, 73.71, 4.858, 0.99232),
}


def rows(d8, d15, d18, d57):
    """Surfaces 1 to 57: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (352.97508, 2.52, (1.51742, 52.43)),  # 1
        (125.57257, 16.587, (1.497, 81.54)),
        (-458.96009, 0.1, None),
        (211.1876, 2.5, (1.7725, 49.6)),
        (79.24715, 17.609, (1.497, 81.54)),  # 5
        (1067.33504, 0.1, None),
        (76.06251, 13.115, (1.497, 81.54)),
        (232.56635, d8, None),
        (38.42859, 1.2, (1.673, 38.26)),
        (18.6669, 9.373, None),  # 10
        (-72.32562, 5.295, (1.80518, 25.42)),
        (-22.88784, 1.01, (1.7725, 49.6)),
        (187.22644, 0.2, None),
        (29.72704, 4.119, (1.497, 81.61)),
        (77.85669, d15, None),  # 15
        (-66.52911, 1.01, (1.497, 81.61)),
        (24.24403, 2.07, (1.8515, 40.78)),
        (37.55704, d18, None),
        (279.6511, 3.927, (1.497, 81.61)),
        (-56.9017, 0.1, None),  # 20
        (58.7977, 6.211, (1.497, 81.61)),
        (-40.71929, 1.2, (1.713, 53.87)),
        (-1266.60726, 0.1, None),
        (41.25278, 4.297, (1.673, 38.26)),
        (-222.19999, 2.681, None),  # 25
        (0.0, 2.816, None),  # 26: stop
        (125.97697, 1.0, (1.883, 40.8)),
        (55.82442, 1.84, None),
        (-134.81359, 1.2, (1.91082, 35.25)),
        (68.09809, 2.565, None),  # 30
        (-43.50111, 1.2, (2.00069, 25.46)),
        (281.21021, 0.1, None),
        (64.31282, 3.339, (1.497, 81.61)),
        (-71.98198, 3.616, None),
        (209.8186, 2.884, (1.497, 81.61)),  # 35
        (-65.39696, 0.1, None),
        (172.57757, 1.992, (1.6727, 32.17)),
        (-301.33916, 0.1, None),
        (59.95037, 2.0, (1.90366, 31.31)),
        (18.68576, 5.942, (1.71736, 29.52)),  # 40
        (-259.48156, 0.1, None),
        (35.3028, 1.269, (1.497, 81.61)),
        (34.14784, 20.0, None),
        (-38.75493, 0.6, (1.7725, 49.6)),
        (12.60063, 3.809, (1.6398, 34.47)),  # 45
        (43.73721, 2.797, None),
        (-46.49233, 1.2, (1.713, 53.87)),
        (68.29722, 0.1, None),
        (32.97782, 6.0, (1.51742, 52.43)),
        (-19.5625, 14.118, None),  # 50
        (54.57055, 1.949, (1.76182, 26.52)),
        (144.29779, 0.1, None),
        (39.585, 4.963, (1.53775, 74.7)),
        (-26.12308, 1.0, (1.90366, 31.31)),
        (-340.09512, 18.334, None),  # 55
        (0.0, 1.0, (1.51633, 64.14)),
        (0.0, d57, None),
    ]


def build(table, epd):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 55, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[54:-1])
    )
print(json.dumps(out))
