"""US4523814A/example-5: zoom lens, 18 elements, 28.82 to 132.448 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d14, s14, d18, d33
    1: (28.82, None, 1.187, 18.624, 17.924, 17.831, 37.7453),
    2: (50.02, None, 13.367, 11.032, 10.332, 9.59, 52.1469),
    3: (103.075, None, 35.417, 5.3, 4.6, 2.63, 63.6905),
    4: (132.448, None, 44.753, 3.207, 2.507, 0.781, 59.9858),
}


def rows(d6, d14, s14, d18, d33):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (377.37, 2.0, (1.80518, 25.4)),  # 1
        (69.147, 1.2, None),
        (70.16, 9.77, (1.72916, 54.7)),
        (-533.185, 0.15, None),
        (69.12, 5.39, (1.883, 40.8)),  # 5
        (178.352, d6, None),
        (183.798, 1.2, (1.883, 40.8)),
        (18.372, 5.7, None),
        (-116.421, 1.3, (1.83481, 42.7)),
        (57.6, 0.1, None),  # 10
        (27.915, 1.0, (1.8044, 39.6)),
        (21, 6.61, (1.7552, 27.5)),
        (-29.21, 1.0, (1.81554, 44.4)),
        (76.7, s14, None),
        (0.0, d14 - s14, None),  # 15: stop
        (26.946, 2.0, (1.7552, 27.5)),
        (22.606, 2.0, None),
        (33.306, 3.3, (1.7725, 49.6)),
        (173.952, d18, None),
        (31.8, 4.5, (1.618, 63.4)),  # 20
        (-289.338, 2.36, None),
        (-32, 1.2, (1.80518, 25.4)),
        (-195, 0.2, None),
        (34.04, 7.12, (1.67, 57.4)),
        (-30.134, 2.0, (1.56873, 63.1)),  # 25
        (-96.9, 0.3, None),
        (165.1, 1.3, (1.883, 40.8)),
        (25.064, 2.3, None),
        (37.98, 5.08, (1.48749, 70.1)),
        (-51.3, 0.2, None),  # 30
        (193.485, 5.06, (1.6668, 33)),
        (-36.395, 4.32, None),
        (-19.08, 1.3, (1.883, 40.8)),
        (-56.405, d33, None),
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


# Where the F-number is not given, 4 is used. No result depends on it.
out = {}
for position, (focal, f_number, *spaces) in POSITIONS.items():
    lens = build(rows(*spaces), focal / (f_number or 4))
    out[f"f_{position}"] = first_order(lens).efl
print(json.dumps(out))
