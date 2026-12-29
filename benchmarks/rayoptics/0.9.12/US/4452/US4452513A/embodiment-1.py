"""US4452513A/embodiment-1: zoom lens, 13 elements, 80 to 195.2 mm, f/4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d11, d14, s14, d22
    1: (80, 4, 3.034, 30.972, 16.708, 15.208, 41.3657),
    2: (195.2, 4, 43.15, 1.366, 6.198, 4.698, 41.3667),
}


def rows(d5, d11, d14, s14, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (109.097, 1.7, (1.80518, 25.4)),  # 1
        (62.65, 8.1, (1.62041, 60.3)),
        (-716, 0.1, None),
        (134.056, 4.0, (1.5168, 64.1)),
        (603.844, d5, None),  # 5
        (-300, 1.0, (1.78797, 47.5)),
        (55, 6.1, (1.7552, 27.6)),
        (-40, 0.9, (1.58144, 40.8)),
        (56.331, 4.1, None),
        (-44.35, 1.1, (1.58913, 61.2)),  # 10
        (177.834, d11, None),
        (155, 5.5, (1.62041, 60.3)),
        (-31.792, 0.9, (1.7552, 27.6)),
        (-68.917, s14, None),
        (0.0, d14 - s14, None),  # 15: stop
        (41.667, 5.3, (1.67025, 57.6)),
        (217.9, 2.0, None),
        (-692.473, 2.0, (1.79504, 28.6)),
        (299.735, 53.4, None),
        (-23.344, 2.4, (1.79668, 45.5)),  # 20
        (-36.254, 0.2, None),
        (72, 5.3, (1.58267, 46.5)),
        (-334.14, d22, None),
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
print(json.dumps(out))
