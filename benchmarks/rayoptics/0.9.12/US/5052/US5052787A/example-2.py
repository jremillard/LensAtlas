"""Viewfinder, 5 elements, angular magnification 0.47 to 1.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (1.005, 12.786),
    2: (8.4, 2.367),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.75969, -1.34854e-05, 8.30418e-09, 2.92583e-09, -1.40754e-11),
    2: (-351.146, -6.15704e-05, 9.40569e-07, -5.03263e-09, 8.44372e-12),
    3: (-0.54508, 6.25642e-05, 2.48782e-06, -2.43062e-08, 6.8118e-11),
    4: (-2.56267, -2.92764e-05, 3.99482e-05, -1.20998e-06, 2.15666e-08),
    5: (92.3758, -0.000141267, 1.43477e-05, -1.79426e-07, 1.22857e-09),
    9: (0.03788, 0.0, 0.0, -6.86433e-08, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (17.092, 6.064, 1.49186),  # 1
        (-80.832, d2, None),
        (-22.152, 1.4, 1.49186),
        (7.293, d4, None),
        (-179.056, 1.0, 1.49186),  # 5
        (33.414, 9.36, None),
        (0.0, 0.5, 1.49186),
        (0.0, 0.45, None),
        (21.5, 1.435, 1.49186),
        (-63.118, 10.0, None),  # 10
        (0.0, 0.0, None),  # 11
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
