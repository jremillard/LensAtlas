"""Zoom lens, 13 elements, 4.743 to 32.255 mm, f/3.5 to 5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 16
EPD = 0.24  # no value depends on it

POSITIONS = {  # d7, d12, d15, d21, d23, d27
    1: (15.604, 0.5699, 3.3071, 7.9513, 1.2577, 0.501744),
    2: (6.9224, 9.9838, 2.5748, 4.4818, 4.7272, 0.503304),
    3: (0.6458, 17.8352, 1.0, 0.9852, 8.2238, 0.508285),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -5.3717e-05, -5.6183e-07, 4.0949e-09, -3.9349e-11),
    21: (0.0, 0.0013083, 4.7871e-05, -2.666e-06, 3.7075e-07),
    24: (0.0, -0.0073547, 0.001381, -8.353e-05, 1.6501e-06),
    25: (0.0, -0.013377, 0.0024865, -0.00015059, 3.0003e-06),
}  # fmt: skip


def rows(d7, d12, d15, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, index."""
    return [
        (60.443, 0.7, 1.85135),  # 1
        (11.737, 4.0, None),
        (0.0, 15.5, 1.90366),
        (0.0, 0.1, None),
        (22.882, 1.69, 1.94595),  # 5
        (165.032, 0.6, 1.7552),
        (16.99, d7, None),
        (22.942, 2.57, 1.62299),
        (-12.475, 0.6, 1.84666),
        (-44.4, 0.1, None),  # 10
        (22.982, 1.62, 1.72916),
        (-54.967, d12, None),
        (-12.239, 0.6, 1.7433),
        (4.115, 2.77, 1.84666),
        (7.704, d15, None),  # 15
        (0.0, 0.5, None),
        (5.227, 5.0, 1.497),
        (-5.774, 0.4, 1.8061),
        (-22.621, 0.1, None),
        (12.341, 1.11, 1.58913),  # 20
        (-18.637, d21, None),
        (-12.577, 0.4, 1.6968),
        (15.069, d23, None),
        (-78.636, 1.45, 1.607),
        (-11.204, 0.5, None),  # 25
        (0.0, 0.5, 1.5168),
        (0.0, d27, None),  # 27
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
