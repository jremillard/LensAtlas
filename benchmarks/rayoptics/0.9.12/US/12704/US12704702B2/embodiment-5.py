"""Zoom lens, 23 elements, 125 to 485 mm, f/5.15 to 6.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d7, d10, d15, d33, d36, d39
    1: (2.6, 5.56, 82.38, 2.61, 11.47, 62.49),
    2: (35.11, 7.66, 39.99, 8.27, 20.12, 55.96),
    3: (53.96, 10.06, 1.4, 10.15, 41.18, 50.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    37: (0.0, -5.61235e-07, 3.2301e-09, -1.63969e-11, 3.48666e-14),
}  # fmt: skip


def rows(d7, d10, d15, d33, d36, d39):
    """Surfaces 1 to 41: radius (0 is flat), thickness, index."""
    return [
        (173.604, 7.74, 1.48749),  # 1
        (-668.668, 0.2, None),
        (260.347, 5.1, 1.497),
        (-4188.383, 25.29, None),
        (138.054, 8.19, 1.43387),  # 5
        (-234.104, 2.0, 1.66565),
        (210.639, d7, None),
        (85.023, 2.26, 1.84666),
        (154.793, 1.8, 1.816),
        (60.709, d10, None),  # 10
        (-324.229, 1.65, 1.72916),
        (158.255, 2.75, None),
        (-82.052, 1.65, 1.72916),
        (92.545, 2.7, 1.85478),
        (2019.792, d15, None),  # 15
        (71.137, 4.64, 1.497),
        (-351.943, 0.15, None),
        (55.256, 5.28, 1.437),
        (-522.509, 0.2, None),
        (43.993, 5.74, 1.497),  # 20
        (-442.271, 1.5, 1.91082),
        (90.035, 8.79, None),
        (0.0, 5.6, None),
        (83.679, 6.5, 1.85478),
        (-37.048, 1.4, 2.001),  # 25
        (32.685, 3.28, None),
        (49.481, 1.4, 2.0509),
        (28.848, 4.09, 1.744),
        (-280.577, 1.7, None),
        (40.975, 4.74, 1.66565),  # 30
        (-44.897, 0.59, None),
        (-55.492, 1.2, 1.7725),
        (106.409, d33, None),
        (-257.743, 2.83, 1.6393),
        (-25.508, 1.2, 1.59282),  # 35
        (30.852, d36, None),
        (-93.406, 2.0, 1.58313),
        (81.856, 6.64, 1.53172),
        (-53.407, d39, None),
        (0.0, 1.3, 1.544),  # 40
        (0.0, 0.8, None),  # 41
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
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_1"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[2])
lens = build(table)
out["f_2"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_2"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
table = rows(*POSITIONS[3])
lens = build(table)
out["f_3"] = focal_length(lens)
# From surface 39, the last one with power, with the plates as thickness / index.
out["bf_3"] = focus(lens) + sum(thickness / (index or 1) for _, thickness, index in table[38:-1])
print(json.dumps(out))
