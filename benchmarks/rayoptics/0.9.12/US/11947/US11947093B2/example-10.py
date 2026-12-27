"""US11947093B2/example-10: zoom lens, 24 elements, 8.982 to 335.078 mm, f/1.87 to 5.06. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d8, d10, d19, d22, d28, d31, d43
    1: (8.982, 1.87, 1.309, 1.321, 63.036, 7.926, 2.94, 39.003, 4.782),
    2: (172.903, 2.61, 57.007, 2.302, 3.132, 1.048, 13.043, 39.003, 4.782),
    3: (17.407, 3.6, 1.309, 1.321, 63.036, 7.926, 28.936, 1.14, 16.651),
    4: (335.078, 5.06, 57.007, 2.302, 3.132, 1.048, 39.039, 1.14, 16.651),
}


def rows(d8, d10, d19, d22, d28, d31, d43):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (386.93778, 2.4, (1.81367, 28.74)),  # 1
        (86.18929, 1.5, None),
        (87.84309, 10.75, (1.437, 95.1)),
        (-552.12081, 0.12, None),
        (108.50289, 8.5, (1.55032, 75.5)),  # 5
        (-768.54054, 0.12, None),
        (71.12891, 6.25, (1.76385, 48.49)),
        (206.79115, d8, None),
        (182.1587, 1.75, (1.52314, 64.11)),
        (694.40336, d10, None),  # 10
        (397.77041, 0.82, (2.0009, 27.88)),
        (17.99649, 5.35, None),
        (420.02406, 0.7, (1.90001, 38)),
        (130.58155, 1.625, None),
        (-193.76278, 5.285, (1.89581, 20.21)),  # 15
        (-18.22288, 0.74, (1.89999, 38)),
        (73.31759, 0.375, None),
        (33.70086, 2.384, (1.85113, 26.37)),
        (103.67522, d19, None),
        (-34.42374, 0.75, (1.89126, 33.53)),  # 20
        (45.51958, 2.05, (1.98576, 16.5)),
        (-492.83009, d22, None),
        (0.0, 2.0, None),  # 23: stop
        (-175.97441, 2.5, (1.75497, 33.32)),
        (-41.60183, 0.12, None),  # 25
        (47.69954, 6.657, (1.60439, 60.99)),
        (-37.50463, 0.92, (1.93033, 18.48)),
        (-98.57693, d28, None),
        (-1582.8476, 3.76, (1.76891, 26.55)),
        (-34.90131, 2.0, (1.88294, 39.6)),  # 30
        (71.31929, d31, None),
        (42.8945, 7.141, (1.516, 52.48)),
        (-91.1585, 0.209, None),
        (34.42702, 6.29, (1.63757, 58.82)),
        (-11148.37558, 0.231, None),  # 35
        (132.0641, 4.777, (1.69728, 56.64)),
        (-47.19426, 2.192, (1.82862, 43.85)),
        (23.58034, 2.424, None),
        (36.73898, 8.152, (1.54358, 75.26)),
        (-24.68383, 2.5, (1.90001, 38)),  # 40
        (-475.97083, 0.12, None),
        (51.037, 3.452, (1.58371, 61.78)),
        (-492.88211, d43, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.05)),  # 45
        (0.0, 5.512, None),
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
