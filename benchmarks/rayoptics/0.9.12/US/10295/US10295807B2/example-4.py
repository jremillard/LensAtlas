"""US10295807B2/example-4: zoom lens, 15 elements, 12.742 to 734.584 mm, f/3.9 to 7.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (12.742, 3.9, 15.029, 199.163, 2.74),
    2: (80.467, 3.89, 105.616, 89.699, 21.617),
    3: (734.584, 7.44, 140.929, 3.112, 72.891),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (217.13137, 2.504, (1.48749, 70.24)),  # 1
        (109.11879, 16.601, (1.497, 81.54)),
        (-334.71666, 1.145, None),
        (121.49144, 12.13, (1.497, 81.54)),
        (0.0, 1.394, None),  # 5
        (-1084.38808, 4.0, (1.801, 34.97)),
        (314.34496, d7, None),
        (2458.85221, 1.0, (2.00069, 25.46)),
        (41.40489, 4.54, None),
        (-50.01329, 7.0, (1.95906, 17.47)),  # 10
        (-19.94426, 1.02, (1.91082, 35.25)),
        (-377.31537, d12, None),
        (82.68537, 3.339, (1.618, 63.33)),
        (-116.39447, 0.1, None),
        (53.5406, 1.163, (1.90366, 31.31)),  # 15
        (27.63487, 5.02, (1.618, 63.33)),
        (772.82848, d17, None),
        (0.0, 7.492, None),  # 18: stop
        (-76.2206, 1.0, (1.89781, 38.22)),
        (121.26208, 1.829, (1.62155, 61.3)),  # 20
        (-521.93034, 6.406, None),
        (20.97422, 3.698, (1.67616, 33.12)),
        (33.20618, 17.397, None),
        (54.26052, 0.934, (1.89226, 38.77)),
        (11.17162, 3.896, (1.5806, 39.94)),  # 25
        (-82.11234, 20.0, None),
        (0.0, 1.5, (1.5168, 64.2)),
        (0.0, 10.288, None),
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
print(json.dumps(out))
