"""US8238036B2/embodiment-1: zoom lens, 17 elements, 51.71 to 193.01 mm, f/4.07 to 5.8. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20

POSITIONS = {  # focal length, F-number, d5, d12, d20, d32
    1: (51.71, 4.07, 1.72, 21.336, 13.128, 17.637),
    2: (80, 4.45, 24.676, 16.243, 13.082, 22.633),
    3: (193.01, 5.8, 50, 3, 16.71, 36.645),
}


def rows(d5, d12, d20, d32):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (176.484, 1.3, (1.80518, 25.5)),  # 1
        (102.46, 4.5, (1.48749, 70.4)),
        (-233.768, 0.1, None),
        (95.195, 3.59, (1.497, 81.6)),
        (2479.446, d5, None),  # 5
        (-219.98, 1.2, (1.83481, 42.7)),
        (25.529, 2.18, None),
        (26.817, 2.5, (1.84666, 23.8)),
        (53.283, 4.36, None),
        (-48.385, 1.2, (1.83481, 42.7)),  # 10
        (40.407, 2.66, (1.84666, 23.8)),
        (-4303.71, d12, None),
        (71.627, 2.77, (1.8061, 33.3)),
        (-95.087, 0.1, None),
        (27.514, 4.07, (1.497, 81.6)),  # 15
        (-155.043, 2.31, None),
        (28.497, 4.1, (1.48749, 70.4)),
        (-37.591, 1.0, (1.84666, 23.8)),
        (34.126, 2.53, None),
        (0.0, d20, None),  # 20: stop
        (99.206, 2.67, (1.62588, 35.7)),
        (-18.227, 0.59, None),
        (-16.616, 0.8, (1.834, 37.3)),
        (-32.731, 1.5, None),
        (-67.417, 1.91, (1.69895, 30.1)),  # 25
        (-19.245, 1.11, None),
        (-19.063, 0.8, (1.83481, 42.7)),
        (83.489, 13.502, None),
        (-14.921, 1.2, (1.618, 63.4)),
        (-29.934, 0.1, None),  # 30
        (157.282, 2.65, (1.834, 37.3)),
        (-58.375, d32, None),
        (0.0, 2.8, (1.5168, 64.2)),
        (0.0, 0.54, None),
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
