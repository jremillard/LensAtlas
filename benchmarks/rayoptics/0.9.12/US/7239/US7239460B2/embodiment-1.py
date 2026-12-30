"""Zoom lens, 10 elements, 7.1 to 20.8 mm, f/2.7 to 5.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 0.37  # no value depends on it

POSITIONS = {  # d8, d17, d21
    1: (24.97, 2.0, 8.66),
    2: (10.12, 21.19, 4.32),
    3: (3.0, 29.98, 2.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (0.0, -5.61271e-05, -7.37943e-07, 2.53758e-09, -6.47395e-11, -6.86746e-13),
    16: (0.0, -0.000341486, 5.4877e-07, 3.09023e-07, -2.70005e-09, 0.0),
    17: (0.0, -9.61879e-05, 2.88638e-06, 1.20886e-07, 5.26196e-10, 0.0),
    20: (0.0, 1.16564e-06, -1.44263e-06, 1.24399e-07, -3.05317e-09, 4.43934e-11),
    21: (0.0, 0.000150538, -2.16088e-06, 1.75255e-07, -4.64734e-09, 6.48892e-11),
}  # fmt: skip


def rows(d8, d17, d21):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (44.146, 0.8, 1.6935),  # 1
        (9.819, 3.8, None),
        (0.0, 14.3, 1.84666),
        (0.0, 1.05, None),
        (-44.758, 0.8, 1.6968),  # 5
        (15.482, 0.01, 1.514),
        (15.482, 3.33, 1.834),
        (-77.604, d8, None),
        (0.0, 0.0, None),
        (14.309, 1.67, 1.72916),  # 10
        (56.703, 1.89, None),
        (18.564, 2.18, 1.6968),
        (-37.513, 0.01, 1.514),
        (-37.513, 0.6, 1.72825),
        (15.758, 2.55, None),  # 15
        (-11.052, 1.8, 1.53048),
        (-9.215, d17, None),
        (-11.544, 0.8, 1.62004),
        (-38.3, 0.1, None),
        (22.361, 4.05, 1.53048),  # 20
        (-11.643, d21, None),
        (7921.062, 1.2, 1.72916),
        (48.388, 1.27, None),
        (0.0, 1.74, 1.54426),
        (0.0, 1.28, None),  # 25
        (0.0, 0.68, 1.5168),
        (0.0, 1.1, None),  # 27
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
out["bf_1"] = focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
