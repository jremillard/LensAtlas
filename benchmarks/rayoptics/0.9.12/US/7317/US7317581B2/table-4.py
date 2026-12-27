"""US7317581B2/table-4: zoom lens, 10 elements, 10.04 to 16.55 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.04, 4.0, 19.33, 38.934518),
    2: (14.0, 4.0, 10.99, 47.293269),
    3: (16.55, 4.0, 7.73, 52.679429),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (76.61, 1.7, (1.72916, 54.7)),  # 1: stop
        (20.208, 5.85, None),
        (33.584, 1.5, (1.83481, 42.7)),
        (15.131, 8.01, None),
        (-2342.039, 1.5, (1.804, 46.6)),  # 5
        (20.269, 0.46, None),
        (18.599, 13.34, (1.69895, 30.1)),
        (-15.0, 1.22, (1.804, 46.6)),
        (299.613, d9, None),
        (47.277, 2.45, (1.66998, 39.3)),  # 10
        (-67.303, 0.1, None),
        (39.712, 4.48, (1.497, 81.6)),
        (-14.12, 6.54, (1.883, 40.8)),
        (-37.05, 1.72, None),
        (-513.777, 1.5, (1.80518, 25.4)),  # 15
        (29.601, 0.6, None),
        (72.884, 2.77, (1.6968, 55.5)),
        (-22.139, d18, None),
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
