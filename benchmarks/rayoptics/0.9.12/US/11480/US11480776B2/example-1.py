"""US11480776B2/example-1: zoom lens, 13 elements, 8.1 to 15.01 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d8, d18, d25
    1: (8.1, 4.1, 30.21, 6.14, 11.78),
    2: (12.51, 4.1, 10.77, 4.56, 20.27),
    3: (15.01, 4.1, 4.99, 4.41, 24.66),
}


def rows(d8, d18, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.116, 2.5, (1.76385, 48.5)),  # 1
        (14.876, 16.64, None),
        (-92.951, 1.35, (1.53775, 74.7)),
        (25.72, 5.46, None),
        (-62.493, 1.2, (1.883, 40.8)),  # 5
        (49.394, 0.24, None),
        (32.654, 5.53, (1.85025, 30.1)),
        (-67.052, d8, None),
        (0.0, 1.0, None),
        (60.17, 2.1, (1.48749, 70.2)),  # 10
        (-179.76, 0.2, None),
        (18.726, 1.0, (1.95375, 32.3)),
        (12.14, 4.15, (1.51742, 52.4)),
        (112.245, 2.5, None),
        (0.0, 7.69, None),  # 15: stop
        (202.105, 0.9, (1.673, 38.3)),
        (13.616, 5.39, (1.76385, 48.5)),
        (-483.548, d18, None),
        (40.721, 5.2, (1.437, 95.1)),
        (-55.177, 0.3, None),  # 20
        (104.194, 7.53, (1.437, 95.1)),
        (-17.208, 1.2, (1.883, 40.8)),
        (-33.706, 2.13, None),
        (-19.687, 1.4, (2.001, 29.1)),
        (-27.835, d25, None),  # 25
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
