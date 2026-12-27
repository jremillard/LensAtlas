"""US7489452B2/table-2: zoom lens, 15 elements, 61.5 to 242.51 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d13, d19, d28; F/4 is assumed, no result depends on it
    1: (61.5, 4.0, 16.23, 32.04, 9.13, 65.497388),
    2: (130.0, 4.0, 49.8, 17.51, 3.9, 83.166256),
    3: (242.51, 4.0, 72.38, 4.0, 2.31, 91.828241),
}


def rows(d6, d13, d19, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (105.463, 2.5, (1.80518, 25.4)),  # 1: stop
        (74.83, 1.94, None),
        (79.653, 9.24, (1.497, 81.6)),
        (-290.868, 1.15, None),
        (71.77, 4.3, (1.48749, 70.2)),  # 5
        (97.987, d6, None),
        (-468.378, 1.8, (1.7725, 49.6)),
        (31.082, 5.32, None),
        (-39.415, 1.85, (1.816, 46.6)),
        (64.085, 4.36, (1.84666, 23.8)),  # 10
        (-95.104, 0.54, None),
        (57.421, 2.7, (1.76182, 26.5)),
        (82.361, d13, None),
        (59.706, 6.0, (1.43875, 95)),
        (-107.075, 0.1, None),  # 15
        (106.112, 3.4, (1.72916, 54.7)),
        (-621.079, 3.0, None),
        (-50.795, 2.1, (1.84666, 23.8)),
        (-120.649, d19, None),
        (33.507, 8.36, (1.5924, 68.3)),  # 20
        (-240.009, 4.97, None),
        (324.972, 2.3, (1.7432, 49.3)),
        (31.213, 3.29, None),
        (299.989, 3.63, (1.60311, 60.7)),
        (-60.867, 0.3, None),  # 25
        (40.858, 10.84, (1.54814, 45.8)),
        (-21.791, 1.5, (1.804, 46.6)),
        (123.329, d28, None),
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
