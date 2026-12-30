"""Zoom lens, 21 elements, 72.0971 to 193.9747 mm, f/4.153 to 4.1454. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d5, d12, d17, d25, d28, d37
    1: (1.6826, 19.5379, 18.5419, 8.8204, 6.1943, 40.549789),
    2: (20.5556, 16.624, 2.5828, 4.8831, 10.1316, 40.481647),
    3: (36.0624, 1.2, 2.5, 2.5, 12.5147, 40.47024),
}


def rows(d5, d12, d17, d25, d28, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, index."""
    return [
        (83.203, 2.0, 2.001),  # 1
        (55.4766, 7.77, 1.497),
        (419.3327, 0.15, None),
        (51.0853, 7.35, 1.59282),
        (308.432, d5, None),  # 5
        (-1503.5723, 1.3, 1.91082),
        (29.6452, 6.65, None),
        (-136.7674, 1.25, 1.48749),
        (34.2978, 3.68, 1.92286),
        (2708.6639, 2.0, None),  # 10
        (-49.5892, 1.5, 1.883),
        (-400.1598, d12, None),
        (-427.0509, 2.36, 1.83481),
        (-71.1442, 0.15, None),
        (104.0471, 3.27, 1.60739),  # 15
        (-76.8219, 1.4, 1.92286),
        (-272.4746, d17, None),
        (58.3638, 2.73, 1.91082),
        (1316.0426, 0.15, None),
        (26.4985, 4.6, 1.497),  # 20
        (179.1786, 1.25, 1.90366),
        (26.01049, 4.0, None),
        (0.0, 0.5, None),
        (45.7937, 2.8, 1.497),
        (-443.3839, d25, None),  # 25
        (115.4683, 2.4, 1.84666),
        (-71.4186, 0.8, 1.7859),
        (29.9919, d28, None),
        (31.3707, 4.57, 1.55332),
        (-48.6845, 0.9, 1.92286),  # 30
        (-78.7921, 3.5, None),
        (124.6055, 1.7, 1.72),
        (34.5372, 6.5, None),
        (-158.5035, 4.09, 1.68893),
        (-23.6711, 1.2, None),  # 35
        (-23.6681, 1.5, 1.883),
        (-110.5113, d37, None),  # 37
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


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
