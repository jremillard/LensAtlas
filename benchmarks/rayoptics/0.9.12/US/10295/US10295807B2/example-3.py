"""US10295807B2/example-3: zoom lens, 14 elements, 12.733 to 734.038 mm, f/3.9 to 7.44. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d12, d17
    1: (12.733, 3.9, 11.744, 205.339, 3.015),
    2: (80.407, 3.89, 107.77, 91.057, 21.271),
    3: (734.038, 7.44, 145.586, 3.146, 71.366),
}


def rows(d7, d12, d17):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (215.84986, 2.5, (1.48749, 70.24)),  # 1
        (97.803, 17.883, (1.497, 81.54)),
        (-349.91122, 0.348, None),
        (130.09067, 11.504, (1.497, 81.54)),
        (0.0, 1.331, None),  # 5
        (-994.32955, 4.0, (1.801, 34.97)),
        (353.45348, d7, None),
        (895.64822, 1.0, (2.00069, 25.46)),
        (42.1717, 5.113, None),
        (-52.08115, 6.755, (1.95906, 17.47)),  # 10
        (-20.54709, 1.02, (1.91082, 35.25)),
        (-433.61467, d12, None),
        (84.79772, 3.423, (1.618, 63.33)),
        (-106.15374, 0.1, None),
        (50.65722, 1.0, (1.90366, 31.31)),  # 15
        (27.03826, 4.475, (1.618, 63.33)),
        (341.26564, d17, None),
        (0.0, 9.07, None),  # 18: stop
        (-68.73274, 1.0, (1.90043, 37.37)),
        (365.91418, 3.396, None),  # 20
        (21.00186, 4.721, (1.70154, 41.24)),
        (36.23985, 16.127, None),
        (53.45602, 1.402, (1.90043, 37.37)),
        (10.19297, 4.964, (1.62004, 36.26)),
        (-145.6918, 20.0, None),  # 25
        (0.0, 1.5, (1.5168, 64.2)),
        (0.0, 9.697, None),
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
