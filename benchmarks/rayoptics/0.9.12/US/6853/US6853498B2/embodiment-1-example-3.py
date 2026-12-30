"""Zoom lens for a digital camera, 4.2-7.8 mm, embodiment 1, example 3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 0.21  # no value depends on it

POSITIONS = {  # d4, d9, d11, d15
    1: (9.6, 3.2, 1.9, 0.8),
    2: (5.0, 4.65, 1.94, 0.8),
    3: (2.7, 6.6, 1.5, 0.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (11.760782, 0.000993564, -0.000141087, 1.57424e-05, -7.51692e-07),
    4: (-6.633252, -9.54146e-05, -0.000178966, 1.75543e-05, -1.10486e-06),
    8: (-1.840994, 0.000755901, -0.000168083, -6.37654e-05, 1.35175e-05),
    9: (27.356347, 0.00564702, -0.000256636, 0.000103222, -8.79959e-05),
    10: (-7730.317375, 0.000205234, -0.000726223, 1.25951e-05, 1.25507e-05),
    11: (-159.156305, -0.00501327, 0.00135939, -0.000359596, 3.73875e-05),
}  # fmt: skip


def rows(d4, d9, d11, d15):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (241.656, 0.7, 1.62041),  # 1
        (4.005, 1.31, None),
        (19.908, 1.77, 1.607),
        (-48.877, d4, None),
        (0.0, 0.6, None),  # 5
        (3.461, 2.28, 1.62041),
        (-8.011, 0.105, None),
        (-7.354, 0.83, 1.607),
        (9.56, d9, None),
        (-115.845, 1.24, 1.5247),  # 10
        (-12.632, d11, None),
        (0.0, 0.48, 1.5168),
        (0.0, 0.2, None),
        (0.0, 0.5, 1.5168),
        (0.0, d15, None),  # 15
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
out["bf_2"] = focus(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
out["bf_3"] = focus(lens)
print(json.dumps(out))
