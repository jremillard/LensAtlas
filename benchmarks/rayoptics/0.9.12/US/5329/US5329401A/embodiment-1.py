"""Zoom lens, 13 elements, 15.45 to 27.3 mm, f/4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12  # not given in the patent
EPD = 0.77  # no value depends on it

POSITIONS = {  # d6, d11, d14, d23
    1: (21.412, 6.575, 7.671, 38.210732),
    2: (3.704, 11.685, 2.561, 47.499271),
    3: (0.398, 13.61, 0.636, 50.998019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 7.9789e-06, -3.9445e-09, 2.4046e-12, 3.156e-15),
}  # fmt: skip


def rows(d6, d11, d14, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (69.6, 2.5, 1.79668),  # 1
        (20.275, 15.5, None),
        (-80.398, 2.0, 1.79668),
        (37.112, 6.0, None),
        (46.526, 5.3, 1.7495),  # 5
        (-815.42, d6, None),
        (26.848, 1.6, 1.80384),
        (14.972, 4.5, 1.4645),
        (97.28, 0.2, None),
        (38.99, 3.0, 1.57501),  # 10
        (-50.4, d11, None),
        (-36.378, 2.3, 1.72825),
        (-13.883, 1.5, 1.6968),
        (128.521, d14, None),
        (24.647, 3.0, 1.51454),  # 15
        (73.993, 0.5, None),
        (41.947, 2.0, 1.7847),
        (24.197, 3.2, None),
        (-103.008, 3.0, 1.59319),
        (-28.765, 0.1, None),  # 20
        (217.566, 8.0, 1.603),
        (-15.505, 2.0, 1.86074),
        (-30.196, d23, None),  # 23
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
