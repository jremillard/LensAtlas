"""US10168514B2/example-2: zoom lens, 22 elements, 19.16 to 72.24 mm, f/2.81. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25

POSITIONS = {  # focal length, F-number, d13, d15, d21, d24
    1: (19.16, 2.81, 0.48, 0.48, 24.79, 20.46),
    2: (38.32, 2.81, 11.12, 14.55, 5.78, 14.77),
    3: (72.24, 2.81, 24.66, 17.67, 3.11, 0.78),
}


def rows(d13, d15, d21, d24):
    """Surfaces 1 to 42: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.49843, 2.29978, (1.910823, 35.25)),  # 1
        (36.60593, 11.93997, None),
        (-170.49497, 2.2226, (1.882997, 40.76)),
        (123.97991, 11.10707, None),
        (78.56359, 4.60994, (1.758931, 24.77)),  # 5
        (178.29774, 7.33912, None),
        (485.11502, 6.97962, (1.496999, 81.54)),
        (-96.3807, 3.93201, None),
        (99.29681, 2.20205, (1.740528, 29.75)),
        (41.15376, 14.42472, (1.53775, 74.7)),  # 10
        (-95.75688, 0.12, None),
        (91.65753, 3.84686, (1.836478, 44.96)),
        (498.10287, d13, None),
        (222.37466, 2.00001, (1.43875, 94.66)),
        (-583.00409, d15, None),  # 15
        (70.44263, 1.22561, (1.911795, 31.76)),
        (27.5349, 5.98172, None),
        (-40.31233, 1.32642, (1.496999, 81.54)),
        (35.38548, 2.1198, None),
        (39.75755, 3.72341, (1.682061, 29.56)),  # 20
        (-146.86589, d21, None),
        (-34.2053, 1.16051, (1.695602, 59.05)),
        (85.48479, 2.05197, (1.80519, 25.47)),
        (-494.16216, d24, None),
        (0.0, 1.39998, None),  # 25: stop
        (196.89361, 2.71797, (1.902, 25.26)),
        (-77.71574, 0.4287, None),
        (32.58302, 7.66309, (1.43875, 94.66)),
        (-36.33941, 1.15971, (1.903658, 31.31)),
        (285.77887, 12.84824, None),  # 30
        (-1547.82841, 3.36648, (1.80519, 25.47)),
        (-47.18327, 3.51424, None),
        (39.27414, 1.82321, (1.85478, 24.8)),
        (19.07778, 5.66929, (1.695602, 59.05)),
        (86.42178, 0.30167, None),  # 35
        (38.85705, 12.74904, (1.496999, 81.54)),
        (-29.08941, 1.47973, (2.001003, 29.13)),
        (29.63583, 18.40185, None),
        (40.01005, 6.78196, (1.531717, 48.84)),
        (-80.05392, 0.0, None),  # 40
        (0.0, 2.3, (1.51633, 64.14)),
        (0.0, 21.01382, None),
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
