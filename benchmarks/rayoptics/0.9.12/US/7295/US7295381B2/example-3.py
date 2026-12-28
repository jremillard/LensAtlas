"""US7295381B2/example-3: zoom lens, 7 elements, 5.66 to 21.34 mm, f/3.18 to 5.96. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, d4, d12, d14
    1: (5.66, 3.18, 21.26, 3.95, 3.49),
    2: (21.34, 5.96, 2.32, 21.1, 3.19),
}


def rows(d4, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-20.461, 0.7, (1.518229, 58.9)),  # 1
        (7.144, 0.74, None),
        (7.509, 1.8, (1.84666, 23.9)),
        (10.165, d4, None),
        (0.0, 0.12, None),  # 5: stop
        (28.847, 1.4, (1.882997, 40.8)),
        (-62.667, 0.1, None),
        (6.434, 2.15, (1.701536, 41.2)),
        (-15.43, 2.0, (1.805181, 25.4)),
        (5.071, 2.76, None),  # 10
        (12.388, 1.2, (1.834807, 42.7)),
        (713.961, d12, None),
        (16.885, 1.5, (1.51633, 64.1)),
        (-38.334, d14, None),
        (0.0, 1.3, (1.51633, 64.1)),  # 15
        (0.0, 0.588182, None),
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
