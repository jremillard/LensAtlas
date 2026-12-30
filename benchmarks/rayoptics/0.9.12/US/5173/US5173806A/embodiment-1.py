"""Zoom viewfinder, angular magnification 0.41 to 0.77. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 13
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (9.116, 5.667, 5.094),
    2: (5.29, 2.175, 12.413),
    3: (1.0, 1.0, 17.868),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 3.0788e-05, -4.0427e-05, 6.2311e-06),
    4: (0.0, 0.00065521, 5.8398e-06, 1.053e-07),
    6: (0.0, 8.6696e-06, -1.9119e-07, 3.5113e-07),
    12: (0.0, 4.3888e-05, -1.5059e-06, 3.3661e-08),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 13: radius (0 is flat), thickness, index."""
    return [
        (-16.4443, 1.0, 1.58362),  # 1
        (128.2557, d2, None),
        (7.656, 5.223, 1.4926),
        (-13.7998, d4, None),
        (-36.5906, 1.0, 1.58362),  # 5
        (71.2092, d6, None),
        (13.6359, 2.9, 1.4926),
        (0.0, 1.0, None),
        (30.7824, 39.9, 1.4926),
        (0.0, 0.82, None),  # 10
        (20.352, 2.5, 1.4926),
        (-43.4091, 13.5, None),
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
