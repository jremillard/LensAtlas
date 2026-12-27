"""US7317581B2/table-6: zoom lens, 10 elements, 10.58 to 17.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.58, 4.0, 18.72, 38.49143),
    2: (14.0, 4.0, 11.32, 45.367582),
    3: (17.7, 4.0, 6.54, 52.79564),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (92.075, 1.7, (1.72916, 54.7)),  # 1: stop
        (19.511, 9.59, None),
        (29.664, 1.5, (1.7725, 49.6)),
        (15.517, 6.17, None),
        (-80.325, 1.5, (1.804, 46.6)),  # 5
        (21.114, 0.84, None),
        (20.228, 9.03, (1.69895, 30.1)),
        (-15.0, 1.29, (1.804, 46.6)),
        (-133.567, d9, None),
        (66.007, 2.45, (1.65128, 38.3)),  # 10
        (-140.781, 0.1, None),
        (24.278, 4.48, (1.497, 81.6)),
        (-15.358, 6.54, (1.883, 40.8)),
        (-37.011, 2.66, None),
        (153.531, 1.5, (1.80518, 25.4)),  # 15
        (24.038, 0.6, None),
        (52.705, 2.77, (1.6968, 55.5)),
        (-26.623, d18, None),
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
