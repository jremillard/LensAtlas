"""Viewfinder, 6 elements, angular magnification 0.29 to 0.72. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.06, 3.84, 0.6),
    2: (4.0, 4.75, 4.76),
    3: (1.34, 1.95, 10.21),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 0.000783504, -7.46906e-06, -4.63678e-07, 1.84215e-08),
    3: (0.0, -0.000795554, -1.25771e-05, 2.56948e-06, -2.91441e-07),
    4: (0.0, -0.000181018, 4.96163e-05, -5.23055e-06, -1.01716e-08),
    5: (0.0, -0.00331806, 4.02877e-06, -1.49531e-05, 4.71839e-07),
    6: (0.0, -0.000899499, 2.34611e-05, -4.98694e-06, 2.44622e-07),
    11: (0.0, -0.00011936, 1.9029e-06, -6.8942e-08, 6.7482e-10),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-11.514, 1.0, 1.58423),  # 1
        (9.303, d2, None),
        (6.103, 1.72, 1.49241),
        (-524.349, d4, None),
        (-13.628, 2.77, 1.49241),  # 5
        (-5.197, d6, None),
        (0.0, 14.67, 1.52542),
        (0.0, 1.0, None),
        (9.102, 29.5, 1.52542),
        (0.0, 1.55, None),  # 10
        (12.554, 2.1, 1.49241),
        (-61.222, 16.5, None),
        (0.0, 0.0, None),  # 13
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


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
