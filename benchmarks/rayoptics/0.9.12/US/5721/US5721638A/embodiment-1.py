"""Zoom viewfinder, angular magnification 0.3 to 0.76. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 23
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d9
    1: (2.8, 11.248, 1.0),
    2: (4.392, 2.968, 7.691),
    3: (2.422, 1.409, 11.229),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-25.12696, -0.001257878, -5.649316e-05, 0.0, 0.0),
    3: (-140.0, -0.004788486, 0.0004715623, -4.032126e-05, 1.127703e-06),
    4: (-4.641725, -0.00434519, 0.0004640355, -3.182307e-05, 8.434182e-07),
    5: (-29.19821, 0.0009407351, -7.973522e-05, 3.90565e-06, -8.93285e-07),
    12: (-19.85379, 0.002335661, -0.0001035986, 3.030414e-06, -6.659352e-08),
}  # fmt: skip


def rows(d2, d4, d9):
    """Surfaces 1 to 23: radius (0 is flat), thickness, index."""
    return [
        (29.528, 1.2, 1.492),  # 1
        (11.652, d2, None),
        (-100.0, 1.1, 1.492),
        (10.984, d4, None),
        (12.964, 1.74, 1.73077),  # 5
        (-10.458, 0.08, None),
        (-9.25, 0.08, 1.84666),
        (211.6, 2.23, 1.48749),
        (-7.04, d9, None),
        (0.0, 13.8, 1.5168),  # 10
        (0.0, 0.7, None),
        (8.015, 2.0, 1.492),
        (17.857, 2.24, None),
        (0.0, 0.68, 1.5168),
        (0.0, 0.0, None),  # 15
        (0.0, 0.68, 1.5168),
        (0.0, 1.91, None),
        (0.0, 25.3, 1.5168),
        (0.0, 1.94, None),
        (24.9, 3.2, 1.56883),  # 20
        (-8.52, 0.8, 1.72825),
        (-17.54, 17.69, None),
        (0.0, 0.0, None),  # 23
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
