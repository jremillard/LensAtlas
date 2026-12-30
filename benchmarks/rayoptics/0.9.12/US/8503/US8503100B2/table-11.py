"""Zoom lens, 11 elements, 4.44 to 65.79 mm, f/3.29 to 5.99. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 0.22  # no value depends on it

POSITIONS = {  # d5, d11, d19, d21
    1: (0.4, 18.246, 4.393, 4.893),
    2: (11.819, 6.155, 2.899, 12.159),
    3: (19.568, 1.331, 23.514, 2.707),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (1.2022, -0.000958566, -4.13376e-05, -6.57337e-07, -2.46907e-07),
    14: (0.0, 1.51758e-05, 1.81944e-06, -2.72186e-06, 7.9642e-08),
    20: (0.0, -0.000177361, -7.79975e-06, 8.58112e-07, -1.18847e-08),
    21: (0.0, -0.0002178, -8.20042e-06, 6.93812e-07, 0.0),
}  # fmt: skip


def rows(d5, d11, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (32.557, 0.9, 1.90366),  # 1
        (20.658, 3.412, 1.497),
        (197.613, 0.1, None),
        (21.399, 2.803, 1.59282),
        (136.038, d5, None),  # 5
        (81.895, 0.57, 1.883),
        (5.339, 2.887, None),
        (-19.894, 0.57, 1.8042),
        (19.894, 0.347, None),
        (12.06, 1.401, 1.94595),  # 10
        (84.737, d11, None),
        (0.0, 0.417, None),
        (6.041, 1.732, 1.58313),
        (-33.182, 0.254, None),
        (6.122, 1.747, 1.48749),  # 15
        (-10.619, 0.42, 1.834),
        (4.908, 0.564, None),
        (46.461, 0.9, 1.48749),
        (-9.678, d19, None),
        (15.156, 1.65, 1.58313),  # 20
        (33.945, d21, None),
        (0.0, 0.8, 1.5168),
        (0.0, 0.8, None),  # 23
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
