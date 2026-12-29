"""US4497547A/embodiment-1: zoom lens, 16 elements, 51.35 to 131.5 mm, f/3.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d29
    1: (51.35, 3.5, 2.956, 27.727, 9.846, 8.846, 39.997),
    2: (90, 3.5, 24.277, 6.833, 9.418, 8.418, 39.997),
    3: (131.5, 3.5, 35.427, 2.852, 2.251, 1.251, 39.997),
}


def rows(d5, d11, d14, s14, d29):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (95.858, 1.7, (1.80518, 25.4)),  # 1
        (49.02, 8.0, (1.6779, 55.6)),
        (214.552, 0.1, None),
        (75.769, 5.0, (1.66672, 48.4)),
        (691.304, d5, None),  # 5
        (-708.168, 1.25, (1.6968, 55.6)),
        (22.809, 5.0, None),
        (-175.109, 1.15, (1.78797, 47.5)),
        (87.266, 0.5, None),
        (35.758, 3.1, (1.80518, 25.4)),  # 10
        (165.776, d11, None),
        (-51.423, 1.15, (1.67025, 57.6)),
        (81.327, 2.95, (1.67163, 38.9)),
        (-169.527, s14, None),
        (0.0, d14 - s14, None),  # 15: stop
        (174.041, 3.25, (1.713, 54)),
        (-63.18, 0.1, None),
        (50.356, 5.0, (1.56384, 60.8)),
        (-70.071, 1.1, (1.79631, 41)),
        (229.755, 0.1, None),  # 20
        (25.187, 5.6, (1.51823, 59)),
        (-745.542, 1.0, None),
        (-262.417, 2.0, (1.79504, 28.6)),
        (37.552, 10.15, None),
        (111.689, 3.0, (1.5168, 64.1)),  # 25
        (-97.52, 20.85, None),
        (-18.386, 2.0, (1.67003, 47.1)),
        (-31.592, 0.1, None),
        (941.473, 4.55, (1.70154, 41)),
        (-72.586, d29, None),  # 30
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
