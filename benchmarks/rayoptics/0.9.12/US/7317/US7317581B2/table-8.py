"""US7317581B2/table-8: zoom lens, 10 elements, 10.71 to 17.7 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.71, 4.0, 18.79, 38.984095),
    2: (14.0, 4.0, 11.97, 45.636341),
    3: (17.7, 4.0, 7.33, 53.110875),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (91.097, 1.7, (1.72916, 54.7)),  # 1: stop
        (19.094, 8.37, None),
        (24.296, 1.5, (1.7725, 49.6)),
        (15.375, 6.67, None),
        (-102.618, 1.5, (1.804, 46.6)),  # 5
        (20.055, 0.84, None),
        (19.572, 9.39, (1.69895, 30.1)),
        (-15.0, 1.2, (1.804, 46.6)),
        (-775.094, d9, None),
        (107.747, 2.45, (1.65128, 38.3)),  # 10
        (-76.232, 0.1, None),
        (25.406, 4.48, (1.497, 81.6)),
        (-15.138, 6.54, (1.883, 40.8)),
        (-35.872, 2.7, None),
        (159.879, 1.5, (1.80518, 25.4)),  # 15
        (25.759, 0.6, None),
        (58.471, 2.77, (1.6968, 55.5)),
        (-26.477, d18, None),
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
