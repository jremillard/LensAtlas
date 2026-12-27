"""US7317581B2/table-5: zoom lens, 10 elements, 10.54 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.54, 4.0, 18.03, 37.007617),
    2: (14.0, 4.0, 10.86, 44.188717),
    3: (18.0, 4.0, 5.99, 52.516821),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (84.146, 1.5, (1.7725, 49.6)),  # 1: stop
        (21.107, 10.53, None),
        (33.45, 1.5, (1.7725, 49.6)),
        (14.368, 6.39, None),
        (-99.851, 1.5, (1.804, 46.6)),  # 5
        (22.858, 0.74, None),
        (20.744, 8.67, (1.69895, 30.1)),
        (-15.0, 1.2, (1.804, 46.6)),
        (-149.965, d9, None),
        (62.461, 2.45, (1.64769, 33.8)),  # 10
        (-62.461, 1.4, None),
        (22.449, 4.48, (1.497, 81.6)),
        (-16.162, 6.54, (1.834, 37.2)),
        (-42.045, 1.17, None),
        (284.711, 1.45, (1.80518, 25.4)),  # 15
        (21.819, 1.68, None),
        (60.349, 2.77, (1.6516, 58.5)),
        (-24.133, d18, None),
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
