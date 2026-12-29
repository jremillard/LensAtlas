"""US4331389A/example-1: zoom lens, 12 elements, 77.064 to 144.997 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d5, d10, d13, s13, d21
    1: (77.064, 4.1, 8.109, 22.851, 3.585, 1.585, 56.1529),
    2: (144.997, 4.1, 27.579, 1.401, 5.564, 3.564, 56.1239),
}


def rows(d5, d10, d13, s13, d21):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (86.431, 3.0, (1.52542, 64.5)),  # 1
        (180.812, 0.2, None),
        (51.821, 1.37, (1.80518, 25.4)),
        (37.63, 7.15, (1.48749, 70.1)),
        (-750.15, d5, None),  # 5
        (-640, 2.0, (1.618, 63.4)),
        (34.04, 4.26, None),
        (-40.35, 1.5, (1.618, 63.4)),
        (51.2, 2.75, (1.80518, 25.4)),
        (-2335.559, d10, None),  # 10
        (107.65, 4.5, (1.6425, 58.4)),
        (-33.299, 1.5, (1.80518, 25.4)),
        (-63.102, s13, None),
        (0.0, d13 - s13, None),  # 14: stop
        (44.962, 2.79, (1.50048, 65.9)),  # 15
        (-1774.426, 2.54, None),
        (23, 2.65, (1.48749, 70.1)),
        (37.63, 9.7, None),
        (180, 2.31, (1.8061, 40.9)),
        (21.73, 12.55, None),  # 20
        (52, 3.5, (1.6485, 53)),
        (-299.94, d21, None),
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
print(json.dumps(out))
