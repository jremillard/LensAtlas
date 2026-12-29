"""US5899585A/example-1: zoom lens, 10 elements, 28.98 to 77.08 mm, f/3.46 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, d8, d17, d21
    1: (28.98, 3.46, 32.88, 3.01, 37.7245),
    2: (50, 4.51, 11.61, 17.95, 37.7019),
    3: (77.08, 5.88, 1.31, 37.21, 37.6252),
}


def rows(d8, d17, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (117.525, 2.7, (1.51633, 64.1)),  # 1
        (689.019, 0.15, None),
        (57.304, 1.5, (1.70154, 41.2)),
        (17.459, 9.79, None),
        (-64.591, 1.3, (1.62299, 58.2)),  # 5
        (54.489, 0.17, None),
        (31.274, 3.82, (1.76182, 26.5)),
        (160.062, d8, None),
        (32.699, 2.98, (1.63854, 55.4)),
        (-89.601, 0.99, None),  # 10
        (0.0, 0.2, None),  # 11: stop
        (22.321, 2.17, (1.66672, 48.3)),
        (58.77, 0.98, None),
        (-122.838, 10.46, (1.78472, 25.7)),
        (17.636, 0.89, None),  # 15
        (34.854, 2.67, (1.58144, 40.8)),
        (-37.818, d17, None),
        (-64.438, 1.3, (1.63854, 55.4)),
        (83.202, 1.94, None),
        (-709.402, 2.77, (1.66672, 48.3)),  # 20
        (-42.415, d21, None),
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
