"""US11567307B2/example-2: zoom lens, 29 elements, 17.3 to 988.3 mm, f/3.6 to 7.62. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, d11, d23, d33
    1: (17.3, 3.6, 9.4493, 258.717, 2.9649),
    2: (130.9, 4.51, 126.697, 109.8837, 34.5504),
    3: (988.3, 7.62, 163.4178, 3.1512, 104.5621),
}


def rows(d11, d23, d33):
    """Surfaces 1 to 52: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (262.68, 22.0, (1.43875, 94.94)),  # 1
        (-346.4618, 2.0, None),
        (-362.4394, 3.0, (1.51633, 64.14)),
        (1520.2617, 1.0, None),
        (474.9879, 10.0, (1.618, 63.33)),  # 5
        (882.9586, 0.5, None),
        (334.8998, 1.5, (1.70154, 41.24)),
        (139.8976, 18.0, (1.43875, 94.94)),
        (1891.3228, 0.5, None),
        (164.5283, 13.9776, (1.43875, 94.94)),  # 10
        (1210.3325, d11, None),
        (-140.4581, 1.0, (1.56384, 60.67)),
        (188.5298, 2.2, None),
        (98.1201, 1.0, (1.58913, 61.13)),
        (77.5904, 3.5, None),  # 15
        (-242.298, 3.0, (1.92286, 18.9)),
        (-53.7526, 1.5, (1.54814, 45.78)),
        (173.2388, 2.0, None),
        (-113.3766, 1.0, (1.497, 81.54)),
        (28.4989, 8.0, (1.51633, 64.14)),  # 20
        (86.9686, 2.5, None),
        (-119.3128, 2.0, (1.741, 52.64)),
        (367.1919, d23, None),
        (89.6955, 4.8214, (1.43875, 94.94)),
        (-107.4861, 0.1202, None),  # 25
        (59.7089, 1.0, (1.90366, 31.34)),
        (51.6163, 4.5, (1.43875, 94.94)),
        (-518.2264, 0.12, None),
        (184.938, 3.0, (1.6968, 55.53)),
        (46.0342, 2.0, None),  # 30
        (59.2152, 7.0, (1.63854, 55.38)),
        (-44.5143, 2.0, (1.72, 41.98)),
        (1477.9789, d33, None),
        (0.0, 2.1937, None),  # 34: stop
        (113.8589, 0.6, (1.883, 40.76)),  # 35
        (52.6534, 3.0, (1.74, 28.3)),
        (204.838, 1.0, None),
        (34.9439, 0.8, (1.651, 56.16)),
        (38.8128, 0.5, None),
        (25.3979, 3.51, (1.43875, 94.94)),  # 40
        (-77.804, 0.8, (1.713, 53.87)),
        (30.2211, 32.614, None),
        (49.3977, 3.0, (1.6727, 32.1)),
        (-28.9922, 0.1, None),
        (283.1228, 3.0, (1.48749, 70.24)),  # 45
        (-18.8563, 1.0, (1.883, 40.76)),
        (-92.9167, 3.0, None),
        (298.2509, 0.8, (1.755, 52.32)),
        (9.8855, 3.0, (1.43875, 94.94)),
        (56.8278, 5.0, None),  # 50
        (0.0, 1.2, (1.51633, 64.14)),
        (0.0, 18.8081, None),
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
