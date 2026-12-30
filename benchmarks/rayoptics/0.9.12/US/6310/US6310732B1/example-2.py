"""Zoom viewfinder, angular magnification 0.46 to 0.62. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (12.683, 0.6),
    2: (8.978, 4.305),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.724718, 0.00048651, -2.8571e-05, 1.9495e-06, -3.4853e-08),
    4: (-1.068956, 0.00014627, -3.6569e-06, 5.7491e-08, -2.9126e-10),
    5: (-0.376274, 0.00022629, -1.3184e-05, 1.6826e-07, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 7: radius (0 is flat), thickness, index."""
    return [
        (-89.577, 2.0, 1.49023),  # 1
        (5.768, d2, None),
        (15.065, 6.0, 1.49023),
        (-8.66, d4, None),
        (-17.063, 1.0, 1.49023),  # 5
        (22.996, 15.0, None),
        (0.0, 0.0, None),  # 7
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
print(json.dumps(out))
