"""US5347399A/example-7: zoom lens, 12 elements, 103.01 to 290 mm, f/4.6 to 5.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, d6, d11, d22
    1: (103.01, 4.6, 2.3, 42.45, 47),
    2: (180, 4.9, 18.09, 22.11, 51.56),
    3: (290, 5.7, 24.1, 1.5, 66.15),
}


def rows(d6, d11, d22):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (102.942, 5.75, (1.56907, 71.3)),  # 1
        (-2238.318, 0.2, None),
        (95.49, 10.31, (1.43875, 95)),
        (-102.72, 0.98, None),
        (-102.802, 2.4, (1.84666, 23.9)),  # 5
        (-207.668, d6, None),
        (453, 5.1, (1.80518, 25.4)),
        (-44.85, 1.5, (1.6968, 55.5)),
        (51.555, 4.5, None),
        (-48.28, 1.5, (1.7725, 49.6)),  # 10
        (237.774, d11, None),
        (97.945, 3.9, (1.6485, 53)),
        (-112.953, 0.2, None),
        (39.443, 7.33, (1.497, 81.6)),
        (-90.719, 0.09, None),  # 15
        (-91.054, 1.5, (1.84666, 23.9)),
        (374.714, 14.7, None),
        (0.0, 34.33, None),  # 18: stop
        (47.73, 3.17, (1.51742, 52.4)),
        (-2275, 1.8, None),  # 20
        (-34.106, 1.5, (1.8061, 40.9)),
        (34.106, 4.74, (1.78472, 25.7)),
        (-211.464, d22, None),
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
