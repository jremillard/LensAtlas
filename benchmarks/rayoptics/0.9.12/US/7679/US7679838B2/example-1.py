"""Zoom lens, 5 elements, 6.12 to 17.81 mm, f/2.94 to 5.43. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 0.31  # no value depends on it

POSITIONS = {  # d3, d7, d9
    1: (10.51, 1.13, 7.77),
    2: (4.0, 1.73, 12.23),
    3: (1.36, 2.08, 17.41),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-101.5047, -0.000610011, 6.09797e-05, -9.27463e-07, -1.47183e-08),
    3: (-0.541522, 0.000866666, -9.11009e-05, 1.43989e-05, -4.96888e-07),
    4: (-0.664615, -0.00161924, -7.11117e-05, -1.21187e-05, 7.87576e-07),
    7: (-0.535901, 0.00356433, 5.78051e-05, -0.000124121, 1.17623e-06),
    8: (0.0, 0.00523646, 0.000282215, -1.78764e-05, 5.89986e-07),
    9: (-11.96716, 0.0019943, 0.000249598, 2.08708e-05, 0.0),
}  # fmt: skip


def rows(d3, d7, d9):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-18.386, 0.6, 1.48749),  # 1
        (4.824, 0.34, 1.63555),
        (6.269, d3, None),
        (4.114, 2.35, 1.58313),
        (-10.675, 0.18, None),  # 5
        (9.909, 0.67, 1.7552),
        (2.955, d7, None),
        (17.454, 1.41, 1.71999),
        (-13.255, d9, None),
        (0.0, 1.0, 1.51633),  # 10
        (0.0, 0.45, None),  # 11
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
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
print(json.dumps(out))
