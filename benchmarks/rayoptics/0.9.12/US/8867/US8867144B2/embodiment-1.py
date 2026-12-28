"""US8867144B2/embodiment-1: zoom lens, 23 elements, 71.8 to 194.5 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23

POSITIONS = {  # focal length, F-number, d7, d10, d17, d22, d41
    1: (71.8, 2.9, 2.2014, 20.5031, 21.2237, 17.8225, 57.005),
    2: (118, 2.9, 25.5869, 13.5, 13.7979, 8.8658, 57.005),
    3: (194.5, 2.9, 39.7471, 18.9574, 1.5461, 1.5, 57.005),
}


def rows(d7, d10, d17, d22, d41):
    """Surfaces 1 to 41: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (133.7102, 2.0, (1.8061, 33.27)),  # 1
        (77.3487, 8.55, (1.437, 95.1)),
        (537.2688, 0.2, None),
        (116.5358, 4.6988, (1.497, 81.61)),
        (298.9745, 0.2, None),  # 5
        (84.2299, 8.2046, (1.497, 81.61)),
        (3112.4218, d7, None),
        (-2017.5362, 3.5529, (1.90366, 31.31)),
        (-106.5734, 1.5, (1.6968, 55.46)),
        (51.7905, d10, None),  # 10
        (226.3153, 1.3, (1.618, 63.39)),
        (60.1827, 3.2285, None),
        (407.1084, 1.3, (1.48749, 70.44)),
        (40.0019, 4.8, (1.80518, 25.46)),
        (205.8653, 3.1602, None),  # 15
        (-66.4978, 1.3, (1.83481, 42.72)),
        (230.8342, d17, None),
        (378.2306, 3.8, (1.7725, 49.62)),
        (-93.1471, 0.2, None),
        (49.2255, 9.6077, (1.48749, 70.44)),  # 20
        (-52.6701, 1.3, (1.83481, 42.72)),
        (497.7462, d22, None),
        (0.0, 3.8462, None),  # 23: stop
        (48.2164, 7.9959, (1.72916, 54.67)),
        (-113.7175, 0.2, None),  # 25
        (45.1106, 4.5932, (1.497, 81.61)),
        (163.1315, 1.8091, None),
        (-99.0801, 1.5, (1.8061, 33.27)),
        (26.4891, 8.349, (1.497, 81.61)),
        (-86.0385, 1.7067, None),  # 30
        (-133.2957, 3.7, (1.80518, 25.46)),
        (-33.1117, 1.0, (1.56883, 56.04)),
        (99.7696, 1.8312, None),
        (-78.7563, 1.0, (1.60342, 38.01)),
        (40.8845, 3.0, None),  # 35
        (118.2041, 7.5038, (1.698, 55.46)),
        (-39.085, 2.5092, None),
        (-29.1014, 1.3, (1.90366, 31.31)),
        (-101.842, 0.2, None),
        (160.349, 3.9189, (1.84666, 23.78)),  # 40
        (-80.3525, d41, None),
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
    lens = build(rows(*spaces), focal / f_number)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
