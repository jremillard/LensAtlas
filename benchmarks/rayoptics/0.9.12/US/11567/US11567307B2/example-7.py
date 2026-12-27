"""US11567307B2/example-7: zoom lens, 27 elements, 58.9 to 2945 mm, f/6.35 to 14.82. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d10, d18, d28
    1: (58.9, 6.35, 119.5806, 293.5368, 2.9992),
    2: (416.5, 8.24, 273.1604, 115.0081, 27.9481),
    3: (2945.0, 14.82, 327.012, 2.2805, 86.8241),
}


def rows(d10, d18, d28):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (327.7181, 3.0, (1.51633, 64.14)),  # 1
        (219.9715, 40.0, (1.43875, 94.94)),
        (-461.8678, 2.0, None),
        (449.0015, 1.5, (1.51633, 64.14)),
        (272.6623, 24.0, (1.43875, 94.94)),  # 5
        (-1642.4371, 14.0, None),
        (-469.8335, 10.0, (1.67003, 47.23)),
        (1686.1997, 1.0, None),
        (179.5434, 15.0, (1.43875, 94.94)),
        (199.7426, d10, None),  # 10
        (631.0258, 4.0, (1.92286, 18.9)),
        (-116.7586, 1.5, (1.51823, 58.9)),
        (103.3786, 3.0, None),
        (92.3565, 7.0, (1.51633, 64.14)),
        (-37.9424, 1.0, (1.497, 81.54)),  # 15
        (43.2698, 5.2, None),
        (-49.2412, 2.0, (1.8919, 37.13)),
        (-1735.8345, d18, None),
        (68.1253, 4.8214, (1.43875, 94.94)),
        (-112.7072, 0.1202, None),  # 20
        (74.8115, 1.0, (1.90366, 31.34)),
        (44.7331, 4.5, (1.43875, 94.94)),
        (-298.7315, 0.12, None),
        (64.6328, 4.0, (1.6968, 55.53)),
        (786.5504, 2.0, None),  # 25
        (-445.4631, 1.0, (1.713, 53.87)),
        (22.4752, 6.5, (1.65844, 50.88)),
        (102.3007, d28, None),
        (0.0, 2.1937, None),  # 29: stop
        (140.9985, 1.5, (1.883, 40.76)),  # 30
        (94.3166, 3.0, (1.8, 29.84)),
        (284.348, 1.8, None),
        (22.1963, 5.01, (1.43875, 94.94)),
        (-60.7235, 0.8, (1.72916, 54.68)),
        (28.147, 22.82, None),  # 35
        (24.5569, 3.0293, (1.6727, 32.1)),
        (-47.5999, 0.5, None),
        (-74.5114, 2.5, (1.48749, 70.24)),
        (-14.5296, 1.0, (1.883, 40.76)),
        (-22.6725, 0.2, None),  # 40
        (17.1057, 0.8, (1.72916, 54.68)),
        (7.723, 2.5, None),
        (-12.0452, 1.0, (1.43875, 94.94)),
        (10.1743, 2.0, None),
        (12.6862, 2.0, (1.43875, 94.94)),  # 45
        (-91.2525, 25.0, None),
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 15.7567, None),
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
