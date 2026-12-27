"""US10895714B2/table-6: zoom lens, 20 elements, 71.96 to 191.62 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d7, d14, d17
    1: (71.96, 4.1, 2.05, 27.92, 13.04),
    2: (117.4, 4.1, 22.87, 18.17, 1.97),
    3: (191.62, 4.1, 35.96, 1.85, 5.2),
}


def rows(d7, d14, d17):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (118.282, 3.27, (1.48749, 70.23)),  # 1
        (263.809, 12.17, None),
        (92.817, 2.1, (1.72439, 32.05)),
        (53.958, 6.08, (1.497, 81.54)),
        (573.02, 0.15, None),  # 5
        (80.74, 4.74, (1.43875, 94.66)),
        (-3060.828, d7, None),
        (-401.987, 1.1, (1.91082, 35.25)),
        (38.614, 4.35, None),
        (-51.918, 1.15, (1.48749, 70.23)),  # 10
        (43.108, 4.33, (1.84666, 23.78)),
        (-113.084, 0.79, None),
        (-59.69, 1.15, (1.7725, 49.6)),
        (2164.74, d14, None),
        (205.952, 5.29, (1.7725, 49.6)),  # 15
        (-31.94, 1.3, (2.001, 29.13)),
        (-68.181, d17, None),
        (0.0, 0.15, None),  # 18: stop
        (30.883, 3.49, (1.804, 46.57)),
        (64.208, 3.15, None),  # 20
        (36.409, 5.74, (1.90366, 31.32)),
        (17.515, 5.17, (1.497, 81.54)),
        (85.459, 2.19, None),
        (57.415, 3.75, (1.85478, 24.8)),
        (-83.56, 1.0, (1.59551, 39.24)),  # 25
        (38.241, 2.7, None),
        (-112.1, 1.0, (1.834, 37.34)),
        (47.109, 4.82, None),
        (320.608, 2.55, (1.91082, 35.25)),
        (-85.737, 0.15, None),  # 30
        (60.025, 6.78, (1.48749, 70.23)),
        (-24.456, 1.4, (1.91082, 35.25)),
        (116.866, 4.72, None),
        (89.543, 4.42, (1.70771, 31.16)),
        (-78.496, 59.42, None),  # 35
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
