"""US11280987B2/example-8: zoom lens, 30 elements, 9.923 to 478.275 mm, f/2.06 to 4.59. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 29

POSITIONS = {  # focal length, F-number, d10, d12, d19, d23, d28
    1: (9.923, 2.06, 1.235, 1.8, 51.098, 106.182, 1.709),
    2: (216.621, 2.08, 48.496, 86.107, 2.278, 2.926, 22.217),
    3: (478.275, 4.59, 47.489, 95.584, 15.2, 2.958, 0.793),
}


def rows(d10, d12, d19, d23, d28):
    """Surfaces 1 to 57: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1488.67328, 3.0, (1.804, 46.53)),  # 1
        (152.78584, 1.5, None),
        (153.8228, 15.0, (1.43387, 95.18)),
        (-582.34417, 12.487, None),
        (268.29986, 5.61, (1.43875, 94.66)),  # 5
        (1011.43318, 0.12, None),
        (178.69638, 10.458, (1.43387, 95.18)),
        (-5918.70118, 0.12, None),
        (138.74356, 11.611, (1.43387, 95.18)),
        (13100.45107, d10, None),  # 10
        (-1653.00583, 2.55, (1.53775, 74.7)),
        (2214.46108, d12, None),
        (346.30453, 1.1, (1.91082, 35.25)),
        (24.31494, 7.256, None),
        (-71.54517, 3.692, (1.9, 20)),  # 15
        (-31.29477, 1.21, (1.89999, 37.88)),
        (195.27825, 0.12, None),
        (50.94502, 3.91, (1.89113, 24.96)),
        (2670.4483, d19, None),
        (-82.65215, 0.96, (1.92, 35.79)),  # 20
        (239.44746, 2.345, (1.9, 22.56)),
        (-105.20983, 0.97, (1.89467, 37.81)),
        (-246.24421, d23, None),
        (-88.81372, 3.772, (1.9, 22.85)),
        (-41.52195, 0.97, (1.86783, 38.33)),  # 25
        (-83.2444, 0.522, None),
        (-68.28328, 0.96, (1.88759, 38.67)),
        (-269.11471, d28, None),
        (0.0, 1.331, None),  # 29: stop
        (1844.95443, 4.375, (1.80631, 48.13)),  # 30
        (-76.43226, 0.12, None),
        (422.88609, 3.335, (1.56307, 73.65)),
        (-139.50489, 0.12, None),
        (136.12314, 3.112, (1.70038, 58.58)),
        (-720.16657, 0.12, None),  # 35
        (78.25926, 8.464, (1.47905, 87.85)),
        (-51.28085, 1.28, (1.88964, 20.52)),
        (-80.90645, 0.12, None),
        (-642.72627, 1.2, (1.9824, 17.74)),
        (209.29773, 5.681, None),  # 40
        (-78.9676, 1.0, (1.84629, 43.37)),
        (59.90897, 0.12, None),
        (44.36939, 2.901, (1.9, 20.27)),
        (93.81275, 52.176, None),
        (63.9842, 10.507, (1.76625, 29.86)),  # 45
        (-110.74987, 1.0, None),
        (82.83461, 2.117, (1.9, 37.17)),
        (23.20327, 6.886, (1.64793, 62.35)),
        (-103.65479, 1.651, None),
        (-38.91659, 2.829, (1.48749, 70.24)),  # 50
        (-23.85286, 1.035, (1.88384, 39.19)),
        (170.20573, 0.987, None),
        (106.70444, 6.394, (1.48749, 70.24)),
        (-27.09617, 0.0, None),
        (0.0, 33.0, (1.60859, 46.44)),  # 55
        (0.0, 13.2, (1.51633, 64.05)),
        (0.0, 11.778, None),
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
