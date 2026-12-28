"""US4770509A/embodiment-4: zoom lens, 8 elements, 36 to 68 mm, f/3.3 to 4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d6, d15
    1: (36, 3.3, 23.536, 45.4462),
    2: (50, None, 9.925, 55.2453),
    3: (68, 4.6, 0.66, 67.8444),
}


def rows(d6, d15):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.177, 1.7, (1.72, 50.28)),  # 1
        (16.693, 7.4, None),
        (-113.68, 1.2, (1.72, 50.28)),
        (49.947, 0.4, None),
        (28.363, 3.6, (1.75692, 31.7)),  # 5
        (130.697, d6, None),
        (60.918, 2.5, (1.62041, 60.29)),
        (-66.782, 0.1, None),
        (18.801, 4.1, (1.6516, 58.54)),
        (-174.777, 1.1, (1.65128, 38.2)),  # 10
        (45.733, 1.55, None),
        (0.0, 1.55, None),  # 12: stop
        (-70.642, 2.8, (1.72825, 28.34)),
        (19.17, 2.4, None),
        (90.708, 2.6, (1.62004, 36.35)),  # 15
        (-26.355, d15, None),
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
