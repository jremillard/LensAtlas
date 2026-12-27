"""US9213173B2/table-7: zoom lens, 13 elements, 82.4 to 156 mm, f/4.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, d6, d14, d18, d23
    1: (82.4, 4.6, 75.38, 5.0, 34.42, 86.968644),
    2: (105.0, 4.6, 43.63, 10.69, 28.72, 92.671561),
    3: (156.0, 4.6, 7.41, 22.97, 16.45, 104.932065),
}


def rows(d6, d14, d18, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.454, 2.5, (1.6968, 55.5)),  # 1
        (42.058, 10.67, None),
        (-547.949, 2.5, (1.60311, 60.7)),
        (124.689, 1.13, None),
        (54.858, 5.88, (1.80518, 25.4)),  # 5
        (79.855, d6, None),
        (220.609, 7.13, (1.8044, 39.6)),
        (-46.37, 2.0, (1.80518, 25.5)),
        (-245.85, 0.1, None),
        (59.262, 4.5, (1.744, 44.9)),  # 10
        (246.738, 3.93, None),
        (114.143, 2.0, (1.54072, 47.2)),
        (21.44, 11.3, (1.497, 81.6)),
        (99.781, d14, None),
        (0.0, 2.4, None),  # 15: stop
        (-73.502, 3.92, (1.85026, 32.3)),
        (-34.368, 2.0, (1.62299, 58.2)),
        (70.209, d18, None),
        (-153.438, 4.7, (1.497, 81.6)),
        (-52.229, 0.1, None),  # 20
        (79.355, 7.5, (1.48749, 70.2)),
        (-50.297, 2.0, (1.816, 46.6)),
        (-230.428, d23, None),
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
