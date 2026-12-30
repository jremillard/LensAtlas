"""Zoom lens, 8 elements, 85.75 to 80.13 mm, f/2.9 to 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d6, d13, d15, d17
    1: (11.06, 11.73, 3.24, 39.012353),
    2: (11.06, 1.0, 5.26, 47.727558),
    3: (0.69, 14.9, 3.24, 38.997404),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -2.7132e-06, 9.1467e-10, 9.6849e-12),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (56.939, 5.29, 1.618),  # 1
        (-721.111, 0.07, None),
        (50.771, 3.46, 1.58913),
        (96.679, 5.27, None),
        (-206.108, 1.4, 1.7847),  # 5
        (110.691, d6, None),
        (0.0, 2.89, None),
        (-39.98, 1.03, 1.57099),
        (38.648, 3.17, None),
        (-132.881, 2.4, 1.7725),  # 10
        (-47.202, 0.07, None),
        (46.518, 6.21, 1.5924),
        (-49.221, d13, None),
        (-79.215, 4.49, 1.7725),
        (-31.23, d15, None),  # 15
        (-26.427, 1.17, 1.66672),
        (-372.198, d17, None),  # 17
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
