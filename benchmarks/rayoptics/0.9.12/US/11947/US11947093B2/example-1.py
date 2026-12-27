"""US11947093B2/example-1: zoom lens, 23 elements, 8.279 to 309.006 mm, f/1.86 to 4.68. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d41
    1: (8.279, 1.86, 0.984, 62.59, 7.996, 2.739, 39.487, 4.756),
    2: (159.374, 2.41, 58.456, 2.661, 1.072, 12.12, 39.487, 4.756),
    3: (16.052, 3.6, 0.984, 62.59, 7.996, 29.536, 1.154, 16.295),
    4: (309.006, 4.68, 58.456, 2.661, 1.072, 38.918, 1.154, 16.295),
}


def rows(d8, d17, d20, d26, d29, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (390.43944, 2.4, (1.89589, 28.87)),  # 1
        (90.61814, 1.5, None),
        (95.43056, 10.75, (1.437, 95.1)),
        (-337.16934, 0.12, None),
        (95.04606, 8.5, (1.55032, 75.5)),  # 5
        (-1215.16137, 0.12, None),
        (71.82253, 6.25, (1.76385, 48.49)),
        (208.69163, d8, None),
        (176.01237, 0.82, (2.00088, 27.62)),
        (17.97546, 5.35, None),  # 10
        (381.86954, 0.7, (1.90001, 38)),
        (130.86188, 1.625, None),
        (-174.71252, 5.285, (1.90001, 20)),
        (-19.50931, 0.74, (1.90001, 38)),
        (74.7641, 0.375, None),  # 15
        (33.36948, 2.518, (1.80145, 24.93)),
        (113.4597, d17, None),
        (-33.70432, 0.75, (1.89999, 32.78)),
        (43.75204, 2.05, (1.98569, 16.5)),
        (-488.75331, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-174.97621, 2.5, (1.82036, 33.9)),
        (-43.86945, 0.12, None),
        (48.60691, 5.188, (1.60265, 61.05)),
        (-37.62027, 0.92, (1.92931, 18.53)),  # 25
        (-94.99906, d26, None),
        (-969.71326, 3.76, (1.72686, 28.66)),
        (-34.89583, 2.0, (1.83604, 44.4)),
        (69.12471, d29, None),
        (39.07251, 8.121, (1.516, 54.54)),  # 30
        (-88.67057, 0.12, None),
        (35.49867, 6.052, (1.57251, 62.21)),
        (856.54362, 0.134, None),
        (124.99705, 4.526, (1.64112, 59.44)),
        (-46.24282, 1.935, (1.78076, 49.14)),  # 35
        (24.29054, 2.427, None),
        (36.83545, 8.11, (1.55741, 73.4)),
        (-23.585, 1.2, (1.87348, 34.26)),
        (-369.55692, 0.12, None),
        (49.88715, 2.816, (1.516, 64.38)),  # 40
        (-377.56889, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.513, None),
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
