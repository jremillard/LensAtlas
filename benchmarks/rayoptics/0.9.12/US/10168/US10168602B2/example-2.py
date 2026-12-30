"""Projection zoom lens, 20 elements, 26.074 to 39.029 mm, f/2.309 to 2.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 25
EPD = 1.0  # no value depends on it

POSITIONS = {  # d14, d18, d20, d25, d37
    1: (18.353, 48.639, 3.255, 28.322, 2.0),
    2: (24.286, 24.71, 21.251, 14.506, 15.816),
    3: (19.606, 13.891, 36.749, 2.0, 28.322),
}


def rows(d14, d18, d20, d25, d37):
    """Surfaces 1 to 45: radius (0 is flat), thickness, index."""
    return [
        (179.442, 2.8, 1.63854),  # 1
        (43.519, 9.886, None),
        (-701.017, 2.5, 1.497),
        (64.293, 9.86, None),
        (-110.31, 2.4, 1.497),  # 5
        (131.179, 0.589, None),
        (80.027, 12.376, 1.54072),
        (-69.901, 1.712, None),
        (-123.849, 3.5, 1.56883),
        (367.356, 7.807, None),  # 10
        (-142.126, 3.6, 1.7552),
        (129.418, 2.639, None),
        (145.534, 9.968, 1.83481),
        (-93.214, d14, None),
        (-142.803, 3.8, 1.58144),  # 15
        (81.385, 3.867, None),
        (125.083, 7.183, 1.90366),
        (-1195.211, d18, None),
        (84.178, 9.104, 1.59282),
        (-293.893, d20, None),  # 20
        (-165.934, 2.1, 1.437),
        (92.595, 2.933, None),
        (113.474, 4.237, 1.6727),
        (408.343, 3.448, None),
        (0.0, d25, None),  # 25
        (90.826, 8.198, 1.437),
        (-96.717, 3.937, None),
        (-78.872, 3.4, 1.7859),
        (57.836, 2.141, None),
        (56.539, 11.593, 1.437),  # 30
        (-69.419, 0.3, None),
        (34.114, 16.06, 1.437),
        (-151.49, 13.384, None),
        (-46.849, 2.2, 1.6968),
        (36.076, 5.47, None),  # 35
        (59.051, 8.941, 1.497),
        (-83.223, d37, None),
        (89.286, 5.533, 1.497),
        (0.0, 0.3, None),
        (90.061, 6.445, 1.59282),  # 40
        (0.0, 17.972, None),
        (0.0, 25.4, 1.5168),
        (0.0, 2.0, None),
        (0.0, 3.0, 1.48749),
        (0.0, 0.483, None),  # 45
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
