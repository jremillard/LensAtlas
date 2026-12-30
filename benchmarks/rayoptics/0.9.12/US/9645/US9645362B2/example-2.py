"""Projection system with a curved mirror, 16 lenses, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 0.21  # no value depends on it
DISTANCE = 9.4  # of the object

POSITIONS = {  # d23, d26, d30, d33
    1: (6.678, 8.961, 3.403, -600.0),
    2: (4.0, 10.793, 4.248, -478.094),
    3: (9.332, 7.163, 2.546, -782.728),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    12: (10.7205, 2.2599e-05, -3.6917e-08, 5.2139e-11, -1.583e-12, 0.0, 0.0),
    27: (0.0, -3.0294e-05, 2.4795e-08, 3.5116e-12, -5.491e-15, 0.0, 0.0),
    28: (0.0, -3.4688e-05, 3.3814e-08, -1.484e-11, 5.867e-15, 0.0, 0.0),
    31: (3.286, 9.4048e-06, 1.0286e-08, -2.0983e-11, 1.5102e-14, -3.9051e-18, 0.0),
    32: (-1.0, -4.2315e-06, 1.203e-08, -7.5394e-12, -5.859e-15, 9.2843e-18, -3.4672e-21),
    33: (-1.0, -3.5735e-08, 8.1044e-12, -1.1988e-14, 2.6318e-18, -3.3105e-22, 1.623e-26),
}  # fmt: skip


def rows(d23, d26, d30, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, index."""
    return [
        (0.0, 27.908, 1.51633),  # 1
        (0.0, 0.0, None),
        (35.294, 9.8, 1.497),
        (-85.567, 0.2, None),
        (33.124, 7.2, 1.497),  # 5
        (-301.905, 0.2, None),
        (64.998, 8.0, 1.51633),
        (-27.374, 1.2, 1.90366),
        (61.009, 0.2, None),
        (21.894, 6.7, 1.51633),  # 10
        (-30.792, 1.6, 1.8322),
        (48.42, 1.0, None),
        (26.724, 6.4, 1.54814),
        (-26.724, 0.615, None),
        (-59.344, 1.2, 1.7859),  # 15
        (29.247, 5.419, None),
        (0.0, 6.1, None),
        (158.188, 4.6, 1.76182),
        (-35.477, 4.3, None),
        (67.005, 1.4, 1.79952),  # 20
        (37.995, 24.589, None),
        (48.661, 9.0, 1.60311),
        (473.356, d23, None),
        (-600.814, 7.0, 1.62299),
        (-68.918, 2.5, 1.80518),  # 25
        (-119.549, d26, None),
        (-245.455, 3.5, 1.53116),
        (117.002, 12.147, None),
        (-49.204, 2.8, 1.80518),
        (-155.067, d30, None),  # 30
        (-74.3, 3.5, 1.53116),
        (148.695, 114.289, None),
        (-62.079, d33, "mirror"),  # 33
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
        glass = ["REFL"] if index == "mirror" else [index] if index else []
        sm.add_surface([radius, thickness, *glass])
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


def magnification(opm):
    return float(opm["analysis_results"]["parax_data"].fod.m)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
# The patent leaves out the minus sign.
out["f"] = abs(focal_length(lens))
lens = build(table, distance=DISTANCE)
out["m_1"] = abs(magnification(lens))
table = rows(*POSITIONS[2])
lens = build(table, distance=DISTANCE)
out["m_2"] = abs(magnification(lens))
table = rows(*POSITIONS[3])
lens = build(table, distance=DISTANCE)
out["m_3"] = abs(magnification(lens))
print(json.dumps(out))
