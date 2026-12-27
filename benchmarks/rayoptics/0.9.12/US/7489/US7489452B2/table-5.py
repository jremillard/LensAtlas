"""US7489452B2/table-5: zoom lens, 14 elements, 61.5 to 242.49 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d6, d11, d17, d26; F/4 is assumed, no result depends on it
    1: (61.5, 4.0, 16.94, 32.43, 10.91, 65.971472),
    2: (130.0, 4.0, 49.53, 17.1, 4.94, 83.889551),
    3: (242.49, 4.0, 71.4, 3.0, 2.77, 93.396288),
}


def rows(d6, d11, d17, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (103.381, 1.8, (1.80518, 25.4)),  # 1: stop
        (75.878, 2.0, None),
        (87.014, 8.8, (1.497, 81.6)),
        (-239.344, 0.72, None),
        (65.866, 4.0, (1.48749, 70.2)),  # 5
        (84.802, d6, None),
        (-5332.62, 1.8, (1.7725, 49.6)),
        (36.109, 6.1, None),
        (-35.745, 1.8, (1.63854, 55.4)),
        (49.217, 4.1, (1.84666, 23.8)),  # 10
        (-234.004, d11, None),
        (63.635, 6.0, (1.43875, 95)),
        (-69.938, 0.3, None),
        (151.16, 2.6, (1.6968, 55.5)),
        (-545.783, 2.85, None),  # 15
        (-49.759, 1.7, (1.84666, 23.8)),
        (-122.508, d17, None),
        (40.243, 5.5, (1.62299, 58.2)),
        (2719.651, 10.8, None),
        (235.429, 1.6, (1.60562, 43.7)),  # 20
        (34.36, 3.08, None),
        (1245.201, 3.8, (1.51633, 64.1)),
        (-50.841, 0.3, None),
        (41.931, 11.0, (1.54814, 45.8)),
        (-27.071, 1.6, (1.804, 46.6)),  # 25
        (159.811, d26, None),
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
