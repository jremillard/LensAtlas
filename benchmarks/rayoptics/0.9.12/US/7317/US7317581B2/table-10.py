"""US7317581B2/table-10: zoom lens, 10 elements, 9.98 to 16.1 mm, f/3.7 to 4.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, d9, d19
    1: (9.98, 3.7, 16.27, 38.772591),
    2: (12.0, 4.0, 10.74, 43.270827),
    3: (16.1, 4.8, 3.79, 52.388928),
}


def rows(d9, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.396, 1.9, (1.72916, 54.7)),  # 1
        (21.0, 12.12, None),
        (102.623, 1.5, (1.7725, 49.6)),
        (17.729, 9.8, None),
        (-832.968, 1.5, (1.883, 40.8)),  # 5
        (22.738, 0.75, None),
        (21.045, 10.0, (1.71736, 29.5)),
        (-16.717, 1.5, (1.883, 40.8)),
        (-96.283, d9, None),
        (40.58, 6.88, (1.66998, 39.3)),  # 10
        (-921.183, 1.5, None),
        (0.0, 1.5, None),  # 12: stop
        (23.503, 6.12, (1.497, 81.6)),
        (-14.577, 2.8, (1.883, 40.8)),
        (-43.338, 1.0, None),  # 15
        (264.137, 1.5, (1.80518, 25.4)),
        (25.756, 0.75, None),
        (77.383, 2.71, (1.6968, 55.5)),
        (-22.827, d19, None),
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
