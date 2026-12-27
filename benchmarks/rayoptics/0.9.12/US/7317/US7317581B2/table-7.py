"""US7317581B2/table-7: zoom lens, 10 elements, 10.61 to 18 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent

POSITIONS = {  # focal length, F-number, d9, d18; F/4 is assumed, no result depends on it
    1: (10.61, 4.0, 19.97, 37.087523),
    2: (14.0, 4.0, 12.78, 43.921917),
    3: (18.0, 4.0, 7.78, 51.980877),
}


def rows(d9, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (89.173, 1.5, (1.7725, 49.6)),  # 1: stop
        (21.887, 9.86, None),
        (29.523, 1.5, (1.7725, 49.6)),
        (13.364, 6.19, None),
        (-100.706, 1.5, (1.804, 46.6)),  # 5
        (24.928, 0.65, None),
        (20.485, 7.71, (1.69895, 30.1)),
        (-15.0, 2.58, (1.804, 46.6)),
        (-236.216, d9, None),
        (56.329, 2.45, (1.64769, 33.8)),  # 10
        (-61.564, 0.1, None),
        (21.705, 4.48, (1.48749, 70.2)),
        (-16.595, 6.54, (1.834, 37.2)),
        (-45.175, 0.96, None),
        (4867.248, 1.5, (1.80518, 25.4)),  # 15
        (21.874, 1.65, None),
        (61.229, 2.77, (1.6516, 58.5)),
        (-23.031, d18, None),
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
