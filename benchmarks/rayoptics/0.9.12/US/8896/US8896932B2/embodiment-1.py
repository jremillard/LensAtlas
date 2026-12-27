"""US8896932B2/embodiment-1: zoom lens, 13 elements, 56.6 to 291 mm, f/4 to 6.25. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d5, d10, d24
    1: (56.6, 4.0, 5.0, 37.217, 45.058037),
    2: (150.0, 4.74, 39.03, 17.114, 58.827794),
    3: (291.0, 6.25, 46.925, 1.0, 87.223504),
}


def rows(d5, d10, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.814, 5.272, (1.618, 63.39)),  # 1
        (-2792.763, 0.25, None),
        (78.123, 2.531, (1.90366, 31.32)),
        (45.117, 7.019, (1.48749, 70.44)),
        (509.707, d5, None),  # 5
        (-447.504, 1.1, (1.72916, 54.67)),
        (21.398, 2.268, (1.92286, 20.88)),
        (39.389, 3.614, None),
        (-37.68, 1.1, (1.83481, 42.72)),
        (-256.905, d10, None),  # 10
        (32.249, 4.985, (1.48749, 70.44)),
        (-76.065, 0.15, None),
        (58.146, 2.5, (1.618, 63.39)),
        (-382.326, 1.5, None),
        (0.0, 0.5, None),  # 15: stop
        (31.206, 2.685, (1.497, 81.61)),
        (328.805, 1.314, None),
        (-65.914, 1.0, (1.84666, 23.78)),
        (105.192, 15.279, None),
        (100.0, 2.747, (1.68893, 31.16)),  # 20
        (-27.266, 0.7, (1.83481, 42.72)),
        (20.0, 5.206, None),
        (31.922, 3.134, (1.59551, 39.22)),
        (-84.916, d24, None),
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
