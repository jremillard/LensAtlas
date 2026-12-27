"""US8081390B2/example-3: zoom lens, 17 elements, 82.4 to 388 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19  # not given in the patent

POSITIONS = {  # focal length, F-number, d5, d13, d19, d21, d26, d29; F/4 is assumed, no result depends on it
    1: (82.4, 4.0, 3.2, 21.21, 3.98, 40.26, 28.3, 41.006255),
    2: (200.0, 4.0, 43.26, 11.6, 13.6, 29.88, 18.33, 61.3359),
    3: (388.0, 4.0, 61.37, 1.4, 23.79, 31.96, 3.92, 73.660635),
}


def rows(d5, d13, d19, d21, d26, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (186.6056, 3.6, (1.80518, 25.4)),  # 1
        (106.6724, 9.5, (1.49782, 82.6)),
        (-236.0925, 0.2, None),
        (79.8692, 7.7, (1.49782, 82.6)),
        (216.1842, d5, None),  # 5
        (1245.4086, 3.8, (1.80518, 25.4)),
        (-62.3722, 1.8, (1.8061, 40.9)),
        (44.6712, 4.0, None),
        (73.9833, 1.7, (1.64, 60.1)),
        (26.4127, 6.0, (1.80384, 33.9)),  # 10
        (95.27, 5.2, None),
        (-49.4813, 2.0, (1.795, 45.3)),
        (802.0738, d13, None),
        (70.7118, 5.5, (1.64, 60.1)),
        (-68.7799, 0.2, None),  # 15
        (48.6749, 5.2, (1.49782, 82.6)),
        (-122.491, 2.0, (1.7725, 49.6)),
        (77.7615, 2.5, None),
        (0.0, d19, None),  # 19: stop
        (-31.8964, 2.5, (1.62041, 60.3)),  # 20
        (-41.3589, d21, None),
        (151.6384, 5.1, (1.48749, 70.5)),
        (-28.9806, 1.5, (1.80518, 25.4)),
        (-49.5568, 0.2, None),
        (57.3841, 2.9, (1.48749, 70.5)),  # 25
        (-762.4247, d26, None),
        (-119.3028, 1.4, (1.795, 45.3)),
        (23.0311, 4.0, (1.80518, 25.4)),
        (68.7798, d29, None),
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
