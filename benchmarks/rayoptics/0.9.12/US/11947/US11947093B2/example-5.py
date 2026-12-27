"""US11947093B2/example-5: zoom lens, 23 elements, 8.297 to 309.814 mm, f/1.85 to 4.83. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 21

POSITIONS = {  # focal length, F-number, d8, d17, d20, d26, d29, d41
    1: (8.297, 1.85, 0.346, 64.265, 4.642, 9.404, 37.016, 4.647),
    2: (159.719, 2.48, 64.55, 4.06, 0.643, 9.404, 37.016, 4.647),
    3: (16.094, 3.6, 0.346, 64.265, 4.642, 27.504, 1.009, 22.558),
    4: (309.814, 4.83, 64.55, 4.06, 0.643, 27.504, 1.009, 22.558),
}


def rows(d8, d17, d20, d26, d29, d41):
    """Surfaces 1 to 44: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1252.34108, 2.4, (1.90001, 32.38)),  # 1
        (91.37726, 1.5, None),
        (95.35696, 10.851, (1.437, 95.1)),
        (-292.99158, 0.12, None),
        (108.15578, 8.841, (1.55032, 75.5)),  # 5
        (-349.82448, 0.12, None),
        (71.15239, 6.25, (1.76385, 48.49)),
        (203.21609, d8, None),
        (93.88671, 0.82, (2.00085, 27.34)),
        (16.89384, 5.35, None),  # 10
        (-3231.04555, 0.7, (1.90001, 38)),
        (244.69949, 1.625, None),
        (-172.34249, 5.896, (1.85169, 22.42)),
        (-17.85715, 0.74, (1.90001, 38)),
        (71.23367, 0.375, None),  # 15
        (32.98529, 2.089, (1.9, 20)),
        (91.251, d17, None),
        (-31.5233, 0.75, (1.87388, 35.44)),
        (43.9935, 2.05, (1.97818, 16.78)),
        (-8722.143, d20, None),  # 20
        (0.0, 2.0, None),  # 21: stop
        (-159.62068, 2.531, (1.82808, 35.67)),
        (-37.47877, 0.12, None),
        (40.81868, 5.725, (1.61606, 60.54)),
        (-39.96623, 0.92, (1.88699, 21.06)),  # 25
        (-230.87626, d26, None),
        (298.74902, 3.475, (1.78112, 25.94)),
        (-37.23092, 2.0, (1.90001, 38)),
        (60.57754, d29, None),
        (56.43348, 7.0, (1.54577, 46.9)),  # 30
        (-133.61464, 0.12, None),
        (35.29106, 7.5, (1.61045, 60.75)),
        (-145.35997, 0.275, None),
        (345.29493, 5.151, (1.64584, 59.21)),
        (-43.52582, 2.5, (1.7384, 41.85)),  # 35
        (24.29801, 1.548, None),
        (35.31089, 8.703, (1.53302, 76.69)),
        (-24.39445, 1.202, (1.87998, 40)),
        (-507.74657, 0.12, None),
        (46.33116, 5.443, (1.57692, 62.04)),  # 40
        (-323.71935, d41, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 5.51, None),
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
