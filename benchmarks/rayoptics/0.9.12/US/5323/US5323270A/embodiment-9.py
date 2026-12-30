"""Camera lens, 11 elements, 294 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.0  # no value depends on it

POSITIONS = {  # object distance, d9, d14, d20
    1: (1e10, 5.0165, 15.8316, 114.25564),
    2: (2229.1145, 15.903, 4.9451, 114.255508),
}


def rows(d9, d14, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (117.164, 14.4, 1.49782),  # 1
        (13032.974, 1.8, None),
        (116.641, 16.8, 1.49782),
        (-416.673, 4.1, None),
        (-336.065, 4.7, 1.7495),  # 5
        (424.016, 33.5998, None),
        (83.576, 3.5, 1.6968),
        (39.318, 13.9, 1.48749),
        (184.818, d9, None),
        (-9945.0, 6.6, 1.80384),  # 10
        (-79.352, 2.3, 1.56384),
        (101.693, 4.6, None),
        (-144.133, 2.3, 1.6516),
        (69.797, d14, None),
        (153.126, 7.6, 1.5186),  # 15
        (-63.142, 2.5, None),
        (-50.501, 2.3, 1.80518),
        (-260.388, 8.7, None),
        (-512.873, 5.4, 1.74077),
        (-67.461, d20, None),  # 20
    ]


def build(table, distance=1e10):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
    for i, (radius, thickness, index) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, index] if index else [radius, thickness])
        if i == min(STOP, len(table)):
            sm.set_stop()
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
distance, *spaces = POSITIONS[1]
table = rows(*spaces)
lens = build(table)
out["f_1"] = focal_length(lens)
distance, *spaces = POSITIONS[2]
table = rows(*spaces)
lens = build(table, distance=distance)
out["m_2"] = magnification(lens)
print(json.dumps(out))
