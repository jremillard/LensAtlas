"""Zoom lens, 18 elements, 14.4 to 27.4 mm, f/2.91 to 2.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 18
EPD = 0.72  # no value depends on it

POSITIONS = {  # d10, d17, d18, d23, d32
    1: (35.272, 2.0, 2.406, 17.76, 38.136322),
    2: (23.314, 5.735, 4.3, 12.837, 41.168532),
    3: (2.681, 14.889, 2.725, 1.9, 54.039155),
}

ASPHERES = {  # surface: K, A4, A6, A8
    4: (-0.9657, -3.51269e-07, -1.01786e-09, 9.51759e-14),
    6: (-1.0391, 6.73249e-06, 2.01986e-09, 0.0),
    32: (-2.6844, 1.12313e-05, 1.0575e-08, 0.0),
}  # fmt: skip


def rows(d10, d17, d18, d23, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, index."""
    return [
        (60.00007, 3.0, 1.804),  # 1
        (32.99999, 8.0, None),
        (43.66262, 2.8, 1.6935),
        (21.77326, 10.0, None),
        (66.75791, 1.9, 1.741),  # 5
        (35.89476, 11.677, None),
        (-102.20375, 2.0, 1.618),
        (68.44125, 3.953, None),
        (57.59931, 5.905, 1.883),
        (-8353.9789, d10, None),  # 10
        (86.93551, 1.15, 1.816),
        (30.24772, 4.604, 1.48749),
        (-635.62903, 0.2, None),
        (68.69195, 2.462, 1.7725),
        (721.76917, 8.778, None),  # 15
        (1048.3708, 2.41, 1.59349),
        (-78.39834, d17, None),
        (0.0, d18, None),
        (-96.51685, 1.15, 1.59349),
        (-4313.7488, 2.5, None),  # 20
        (-77.26639, 1.15, 1.72916),
        (97.91601, 2.373, 1.80809),
        (-388.14126, d23, None),
        (30.0, 2.856, 1.741),
        (22.73754, 5.338, 1.49782),  # 25
        (155.18278, 0.4, None),
        (30.41105, 1.15, 1.816),
        (19.08159, 9.044, 1.55332),
        (-68.93485, 0.2, None),
        (-508.10216, 1.15, 1.90265),  # 30
        (22.37987, 6.933, 1.59319),
        (-96.52428, d32, None),  # 32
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
        if i in ASPHERES:
            conic, *terms = ASPHERES[i]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def focal_length(opm):
    """1 / power, also if the last medium is not air."""
    return float(opm["analysis_results"]["parax_data"].fod.fl_obj)


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["f_1"] = focal_length(lens)
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
