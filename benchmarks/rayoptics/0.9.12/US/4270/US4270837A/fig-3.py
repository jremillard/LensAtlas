"""Periscope viewfinder, 8 elements, life size. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

ASPHERES = {  # surface: K, A4
    1: (0.0, -6.102374e-05),
    2: (0.0, 6.102374e-05),
    3: (0.0, -6.102374e-05),
    4: (0.0, 6.102374e-05),
    13: (0.0, -2.471462e-05),
    14: (0.0, 2.471462e-05),
    15: (0.0, -2.471462e-05),
    16: (0.0, 2.471462e-05),
}  # fmt: skip

ROWS = [  # radius (0 is flat), thickness, index
    (15.46098, 3.048, 1.4917),  # 1
    (-15.46098, 30.8102, None),
    (15.46098, 3.048, 1.4917),
    (-15.46098, 0.0508, None),
    (-15.46098, 0.762, 1.5168),  # 5
    (70.02272, 46.12894, None),
    (-52.64912, 2.54, 1.5168),
    (-34.30778, 0.254, None),
    (31.16326, 2.54, 1.5168),
    (-320.49212, 63.26886, None),  # 10
    (-22.02434, 0.762, 1.5168),
    (67.183, 0.0508, None),
    (20.4978, 3.048, 1.4917),
    (-20.4978, 39.00424, None),
    (20.4978, 3.048, 1.4917),  # 15
    (-20.4978, 15.24, None),
    (0.0, -385.4023, None),  # 17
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
lens = build(ROWS)
out["gamma"] = angular_magnification(lens)
print(json.dumps(out))
