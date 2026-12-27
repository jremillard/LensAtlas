"""US10146031B2/example-1: zoom lens, 26 elements, 12.19 to 487.612 mm, f/3.62 to 4.56. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 27

POSITIONS = {  # focal length, F-number, d8, d18, d26
    1: (12.19, 3.62, 3.546, 155.974, 1.889),
    2: (65.194, 3.62, 74.883, 70.934, 15.592),
    3: (487.612, 4.56, 106.072, 4.734, 50.603),
}


def rows(d8, d18, d26):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.01891, 5.25, (1.5168, 64.2)),  # 1
        (80.23895, 23.214, (1.497, 81.54)),
        (-549.12904, 0.85, None),
        (128.2607, 5.018, (1.72, 43.69)),
        (70.39152, 18.255, (1.497, 81.54)),  # 5
        (0.0, 3.006, None),
        (-345.92913, 5.0, (1.7859, 44.2)),
        (-15295.12488, d8, None),
        (571.37563, 1.0, (1.713, 53.87)),
        (53.49406, 2.544, None),  # 10
        (235.62497, 1.01, (1.7725, 49.6)),
        (23.39106, 6.541, (1.80518, 25.42)),
        (129.75819, 2.167, None),
        (-109.41794, 1.2, (1.618, 63.33)),
        (97.01064, 5.845, None),  # 15
        (-47.46381, 2.776, (1.79952, 42.22)),
        (-29.31256, 1.21, (1.62299, 58.16)),
        (202.82601, d18, None),
        (73.32901, 3.714, (1.43875, 94.66)),
        (-76.72533, 0.1, None),  # 20
        (72.42878, 1.0, (1.91082, 35.25)),
        (36.91887, 4.404, (1.497, 81.54)),
        (-154.17556, 0.1, None),
        (63.38389, 4.103, (1.497, 81.54)),
        (-64.48369, 4.554, (1.713, 53.87)),  # 25
        (-250.68349, d26, None),
        (0.0, 2.379, None),  # 27: stop
        (-49.51062, 3.58, (1.51823, 58.9)),
        (20.55757, 2.062, (1.91082, 35.25)),
        (40.477, 2.672, None),  # 30
        (36.98893, 1.0, (1.51823, 58.9)),
        (22.01934, 0.752, None),
        (34.99174, 2.866, (1.64769, 33.79)),
        (-56.98495, 2.47, None),
        (-72.86629, 1.017, (2.001, 29.13)),  # 35
        (46.73866, 30.754, None),
        (131.09625, 2.658, (1.69895, 30.13)),
        (-102.60004, 6.918, None),
        (54.73906, 2.723, (1.59522, 67.73)),
        (-87.10275, 0.103, None),  # 40
        (38.76963, 1.0, (1.804, 46.58)),
        (15.42468, 6.005, (1.497, 81.54)),
        (-41.95437, 0.2, None),
        (-46.04547, 1.232, (1.91082, 35.25)),
        (-285.43763, 20.0, None),  # 45
        (0.0, 1.5, (1.5168, 64.2)),
        (0.0, 6.416, None),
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
    # From surface 45, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[44:-1])
    )
print(json.dumps(out))
