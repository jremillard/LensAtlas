"""US10955644B2/example-19: zoom lens, 24 elements, 149.85 to 383.85 mm, f/4.49 to 4.48. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d5, d10, d15, d22, d25, d28
    1: (149.85, 4.49, 2.84, 65.1, 3.1, 17.8, 5.0, 6.23),
    2: (235.09, 4.49, 25.9, 33.85, 11.29, 13.54, 8.05, 7.44),
    3: (383.85, 4.48, 44.24, 1.8, 25.0, 3.0, 18.7, 7.33),
}


def rows(d5, d10, d15, d22, d25, d28):
    """Surfaces 1 to 40: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.66, 12.34, (1.48749, 70.23)),  # 1
        (4723.991, 0.2, None),
        (109.753, 3.6, (1.72047, 34.71)),
        (62.259, 17.24, (1.43875, 94.66)),
        (2255.011, d5, None),  # 5
        (-218.647, 2.2, (1.6968, 55.53)),
        (46.547, 7.5, (1.85025, 30.05)),
        (140.697, 3.27, None),
        (-397.467, 1.8, (1.48749, 70.23)),
        (90.053, d10, None),  # 10
        (90.812, 6.5, (1.618, 63.4)),
        (-223.265, 11.9, None),
        (136.6, 6.8, (1.497, 81.54)),
        (-90.555, 2.0, (1.8, 29.84)),
        (-522.62, d15, None),  # 15
        (0.0, 2.0, None),  # 16: stop
        (78.264, 2.0, (1.95375, 32.32)),
        (32.106, 8.16, (1.497, 81.54)),
        (-81.298, 1.8, (1.85025, 30.05)),
        (-308.61, 0.3, None),  # 20
        (38.195, 4.54, (1.738, 32.26)),
        (341.955, d22, None),
        (595.928, 1.0, (1.7725, 49.6)),
        (21.166, 2.0, (1.8081, 22.76)),
        (27.947, d25, None),  # 25
        (32.525, 2.0, (1.8081, 22.76)),
        (134.186, 1.0, (1.883, 40.76)),
        (19.58, d28, None),
        (54.449, 3.5, (1.43875, 94.66)),
        (-28.871, 3.0, None),  # 30
        (153.778, 3.0, (1.85478, 24.8)),
        (-29.747, 1.0, (1.755, 52.32)),
        (20.074, 4.02, None),
        (-26.292, 1.0, (1.883, 40.76)),
        (-49.083, 3.0, None),  # 35
        (42.128, 5.2, (1.69895, 30.13)),
        (-21.482, 0.2, None),
        (-25.0, 4.2, (1.85478, 24.8)),
        (-14.925, 1.5, (1.94595, 17.98)),
        (-47.324, 28.08, None),  # 40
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
