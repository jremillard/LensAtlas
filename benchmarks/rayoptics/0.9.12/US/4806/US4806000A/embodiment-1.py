"""US4806000A/embodiment-1: zoom lens, 15 elements, 28.8 to 83.3 mm, f/3.5 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d9, d15, s15, d20, d26
    1: (28.8, 3.5, 41.311, 2.945, 1.945, 19.92, 39.287),
    2: (83.3, 4, 0.835, 20.744, 19.744, 2.12, 57.087),
}


def rows(d9, d15, s15, d20, d26):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.991, 3.0, (1.48749, 70.2)),  # 1
        (431.194, 0.1, None),
        (75.043, 1.7, (1.717, 48.1)),
        (25.703, 7.9, None),
        (-1130.61, 1.2, (1.79668, 45.5)),  # 5
        (29.317, 3.9, (1.80458, 25.5)),
        (56.658, 0.25, None),
        (34.009, 2.4, (1.86074, 23)),
        (47.268, d9, None),
        (36.551, 1.2, (1.86074, 23)),  # 10
        (22.699, 7.4, (1.48749, 70.2)),
        (-29.749, 1.2, (1.58144, 40.8)),
        (-52.051, 0.1, None),
        (32.773, 3.6, (1.60311, 60.7)),
        (-1305.526, s15, None),  # 15
        (0.0, d15 - s15, None),  # 16: stop
        (-100.418, 1.9, (1.7847, 26.1)),
        (-32.631, 1.0, (1.5168, 64.1)),
        (410.041, 1.3, None),
        (-51.601, 1.2, (1.51835, 60.3)),  # 20
        (36.052, d20, None),
        (849.83, 5.4, (1.58913, 61.2)),
        (-29.228, 0.1, None),
        (94.23, 3.7, (1.6228, 57)),
        (-70.653, 2.7, None),  # 25
        (-29.86, 1.2, (1.79504, 28.6)),
        (-156.189, d26, None),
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
