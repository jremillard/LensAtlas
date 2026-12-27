"""US10895714B2/table-5: zoom lens, 20 elements, 67.16 to 181.31 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d14, d17
    1: (67.16, 4.1, 1.87, 27.16, 13.45),
    2: (110.69, 4.1, 22.82, 17.37, 2.3),
    3: (181.31, 4.1, 35.78, 1.0, 5.71),
}


def rows(d7, d14, d17):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (124.48, 3.36, (1.48749, 70.23)),  # 1
        (347.938, 12.18, None),
        (107.441, 2.1, (1.62606, 39.09)),
        (46.739, 6.73, (1.497, 81.54)),
        (302.58, 0.15, None),  # 5
        (71.156, 5.26, (1.43875, 94.66)),
        (-729.623, d7, None),
        (-393.869, 1.1, (1.91082, 35.25)),
        (38.677, 4.89, None),
        (-46.952, 1.15, (1.48749, 70.23)),  # 10
        (45.354, 4.31, (1.84666, 23.78)),
        (-102.877, 0.64, None),
        (-62.785, 1.15, (1.7725, 49.6)),
        (1106.189, d14, None),
        (219.679, 5.25, (1.7725, 49.6)),  # 15
        (-32.206, 1.3, (2.001, 29.13)),
        (-67.327, d17, None),
        (0.0, 0.15, None),  # 18: stop
        (31.728, 3.53, (1.804, 46.57)),
        (72.353, 2.95, None),  # 20
        (36.352, 5.58, (1.90366, 31.32)),
        (17.617, 4.98, (1.497, 81.54)),
        (88.734, 4.72, None),
        (62.192, 3.71, (1.85478, 24.8)),
        (-66.129, 1.0, (1.59551, 39.24)),  # 25
        (47.81, 2.07, None),
        (-94.527, 1.0, (1.834, 37.34)),
        (39.028, 2.4, None),
        (204.293, 2.82, (1.91082, 35.25)),
        (-78.35, 0.15, None),  # 30
        (58.344, 6.17, (1.48749, 70.23)),
        (-25.5, 1.4, (1.91082, 35.25)),
        (103.33, 9.39, None),
        (92.382, 4.64, (1.6546, 37.95)),
        (-70.742, 50.39, None),  # 35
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
    out[f"bf_{position}"] = first_order(lens).bfl
print(json.dumps(out))
