"""US7317581B2/table-2: zoom lens, 10 elements, 9.87 to 16.1 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (9.87, 4.0, 17.25, 38.961539),
    2: (12.0, 4.0, 11.91, 43.840261),
    3: (16.1, 4.0, 5.6, 53.238341),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (74.311, 1.8, (1.72916, 54.7)),  # 1: stop
        (19.319, 11.14, None),
        (48.235, 1.5, (1.83481, 42.7)),
        (15.786, 5.39, None),
        (-499.13, 1.5, (1.883, 40.8)),  # 5
        (22.64, 0.59, None),
        (20.418, 10.3, (1.71736, 29.5)),
        (-15.0, 1.5, (1.883, 40.8)),
        (-114.741, d9, None),
        (30.367, 2.5, (1.66998, 39.3)),  # 10
        (-42.308, 0.8, None),
        (-120.855, 8.71, (1.497, 81.6)),
        (-11.149, 7.0, (1.883, 40.8)),
        (-33.149, 1.3, None),
        (-262.661, 1.5, (1.80518, 25.4)),  # 15
        (29.526, 0.21, None),
        (41.766, 3.05, (1.6968, 55.5)),
        (-21.2, d18, None),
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
