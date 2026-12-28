"""US11175486B2/example-5: zoom lens, 30 elements, 20.859 to 800.97 mm, f/4.08 to 7.87. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 24

POSITIONS = {  # focal length, F-number, d7, d16, d23
    1: (20.859, 4.08, 3.296, 199.439, 3.28),
    2: (412.583, 5.9, 136.712, 31.078, 38.225),
    3: (800.97, 7.87, 146.736, 4.83, 54.449),
}


def rows(d7, d16, d23):
    """Surfaces 1 to 57: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (153.19131, 4.6, (1.48749, 70.24)),  # 1
        (119.88632, 0.675, None),
        (119.93016, 17.42, (1.43875, 94.94)),
        (-379.37194, 4.737, None),
        (141.69387, 18.905, (1.43875, 94.94)),  # 5
        (-273.69704, 4.779, (1.72, 50.23)),
        (273.69704, d7, None),
        (65.33934, 3.978, (1.8044, 39.58)),
        (287.88459, 8.879, None),
        (158.30087, 1.0, (1.801, 34.97)),  # 10
        (31.6161, 4.596, None),
        (-35.31482, 2.741, (1.603, 65.44)),
        (-2518.69717, 1.002, None),
        (-84.83867, 5.364, (1.8, 29.84)),
        (-19.9777, 1.614, (1.713, 53.87)),  # 15
        (219.92655, d16, None),
        (124.05346, 3.22, (1.497, 81.61)),
        (-124.05346, 0.162, None),
        (60.44871, 4.071, (1.497, 81.61)),
        (-388.71718, 0.998, None),  # 20
        (54.79019, 1.507, (1.91082, 35.25)),
        (27.7731, 4.996, (1.53775, 74.7)),
        (3603283.43849, d23, None),
        (0.0, 2.474, None),  # 24: stop
        (603.15211, 2.6, (1.738, 32.33)),  # 25
        (-59.08978, 0.94, None),
        (-30.21174, 1.374, (1.83481, 42.72)),
        (98.32901, 2.102, None),
        (104.01203, 5.013, (1.51823, 58.9)),
        (-25.35503, 2.0, None),  # 30
        (-111.52618, 0.98, (1.717, 47.93)),
        (58.81803, 0.979, None),
        (-121.76401, 0.6, (1.72, 46.02)),
        (91.83343, 0.1, None),
        (18.60375, 3.494, (1.8, 29.84)),  # 35
        (42.53157, 2.38, None),
        (1000.95384, 0.908, (1.6134, 44.27)),
        (18.27993, 2.569, None),
        (43.84495, 3.346, (1.65412, 39.68)),
        (-43.84495, 0.1, None),  # 40
        (22.15022, 4.67, (1.51742, 52.43)),
        (-31.40539, 1.0, (1.85478, 24.8)),
        (293.59443, 5.881, None),
        (-43.27943, 0.95, (1.7725, 49.6)),
        (15.82251, 2.921, (1.6398, 34.47)),  # 45
        (43.4392, 1.034, None),
        (-54.17723, 1.062, (1.713, 53.87)),
        (39.49822, 1.54, None),
        (38.92754, 4.29, (1.51742, 52.43)),
        (-19.20136, 19.987, None),  # 50
        (41.12104, 2.013, (1.80518, 25.42)),
        (152.14239, 0.98, None),
        (129.01522, 3.638, (1.53775, 74.7)),
        (-22.72792, 1.0, (1.834, 37.21)),
        (-396.71793, 10.217, None),  # 55
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, 0.896, None),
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
