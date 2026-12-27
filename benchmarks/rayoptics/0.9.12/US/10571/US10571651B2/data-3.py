"""US10571651B2/data-3: zoom lens, 11 elements, 51.65 to 49.59 mm, f/2.88 to 4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, d6, d10
    1: (51.65, 2.88, 0.94, 7.61),
    2: (49.59, 4.0, 6.9, 1.65),
}


def rows(d6, d10):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.913, 1.8, (1.57501, 41.5)),  # 1
        (22.917, 12.6, None),
        (-213.186, 1.4, (1.60342, 38)),
        (42.834, 1.14, None),
        (34.281, 8.5, (1.66998, 39.3)),  # 5
        (-198.193, d6, None),
        (98.2, 1.4, (1.6779, 55.3)),
        (28.251, 7.32, None),
        (36.514, 4.2, (1.95375, 32.3)),
        (161.103, d10, None),  # 10
        (71.427, 8.2, (1.497, 81.5)),
        (-24.115, 1.8, (1.78472, 25.7)),
        (-37.517, 9.59, None),
        (0.0, 1.99, None),  # 14: stop
        (34.015, 2.9, (1.7495, 35.3)),  # 15
        (26.603, 4.87, None),
        (-18.44, 1.0, (1.95375, 32.3)),
        (101.982, 6.5, (1.497, 81.5)),
        (-21.254, 0.15, None),
        (2345.521, 6.1, (1.91082, 35.3)),  # 20
        (-39.109, 57.68, None),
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
