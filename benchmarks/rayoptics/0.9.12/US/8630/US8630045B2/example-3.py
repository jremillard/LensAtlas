"""US8630045B2/example-3: zoom lens, 14 elements, 4.58 to 89.25 mm, f/1.95 to 2.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, d8, d15, d20, d27
    1: (4.58, 1.95, 0.9, 50.38, 15.72, 7.86),
    2: (89.25, 2.88, 48.38, 2.9, 16.05, 7.53),
}


def rows(d8, d15, d20, d27):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (330.2428, 2.5, (1.805181, 25.42)),  # 1
        (61.4774, 4.0, None),
        (146.4821, 4.5, (1.48749, 70.23)),
        (-684.6452, 0.2, None),
        (107.3772, 6.0, (1.496999, 81.54)),  # 5
        (-221.4854, 0.2, None),
        (47.5, 6.5, (1.712995, 53.87)),
        (758.7485, d8, None),
        (85.8549, 0.8, (1.882997, 40.76)),
        (9.2454, 4.5, None),  # 10
        (-39.9564, 0.7, (1.834807, 42.71)),
        (30.8895, 0.2, None),
        (17.3949, 3.81, (1.808095, 22.76)),
        (-38.7563, 0.75, (1.834807, 42.71)),
        (769.9194, d15, None),  # 15
        (0.0, 3.5, None),  # 16: stop
        (75.704, 2.0, (1.84666, 23.78)),
        (-99.553, 2.07, None),
        (-17.7979, 0.8, (2.000694, 25.46)),
        (-22.1112, d20, None),  # 20
        (35.05, 3.0, (1.603112, 60.64)),
        (-52.3421, 0.1, None),
        (25.1829, 0.8, (1.84666, 23.78)),
        (12.4429, 4.21, (1.496999, 81.54)),
        (339.9522, 0.1, None),  # 25
        (38.8547, 3.0, (1.754999, 52.32)),
        (76.6615, d27, None),
        (0.0, 12.8, (1.701546, 41.1)),
        (0.0, 3.55, (1.516798, 64.2)),
        (0.0, 2.21, None),  # 30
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
