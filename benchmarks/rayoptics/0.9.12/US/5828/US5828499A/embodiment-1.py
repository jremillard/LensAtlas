"""Zoom lens, 13 elements, 35.9994 to 171.2472 mm, f/3.44 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 12
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d19, d25
    1: (2.125, 5.5759, 1.9251, 17.223, 7.5),
    2: (12.2703, 4.4709, 3.0301, 7.6584, 32.4216),
    3: (23.5222, 1.25, 6.251, 1.8688, 74.6205),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (0.0, -2.059e-05, 1.3875e-08, -1.0571e-09, -4.308e-12),
}  # fmt: skip


def rows(d3, d9, d11, d19, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, index."""
    return [
        (64.4581, 4.0, 1.48749),  # 1
        (-36.9722, 1.375, 1.86074),
        (-56.7475, d3, None),
        (-33.5253, 1.125, 1.8155),
        (24.1962, 1.25, None),  # 5
        (20.7363, 3.125, 1.80458),
        (-58.5771, 0.625, None),
        (-26.7377, 1.125, 1.8155),
        (110.9249, d9, None),
        (85.8044, 2.125, 1.5168),  # 10
        (-24.8231, d11, None),
        (0.0, 2.25, None),
        (-42.035, 1.25, 1.58518),
        (-62.4264, 0.375, None),
        (32.707, 3.375, 1.48749),  # 15
        (-13.7978, 1.25, 1.86074),
        (-22.0324, 1.75, None),
        (-25.0, 1.625, 1.49108),
        (-20.8237, d19, None),
        (-95.9566, 3.125, 1.80458),  # 20
        (-23.7547, 0.125, None),
        (-45.4547, 1.25, 1.8042),
        (-291.6725, 4.625, None),
        (-15.3382, 1.5, 1.8155),
        (-614.1443, d25, None),  # 25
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
