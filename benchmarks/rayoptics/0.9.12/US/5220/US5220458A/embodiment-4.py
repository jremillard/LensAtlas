"""Zoom viewfinder, angular magnification 0.52 to 0.96. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4
    1: (9.951, 18.79),
    2: (5.09, 22.357),
    3: (1.482, 27.242),
}

ASPHERES = {  # surface: K, A8, A10
    4: (-3.41, -5.4379e-08, 6.5121e-09),
    9: (-2.3, -6e-10, 0.0),
}  # fmt: skip


def rows(d2, d4):
    """Surfaces 1 to 11: radius (0 is flat), thickness, index."""
    return [
        (-13.5816, 1.3, 1.5741),  # 1
        (82.1266, d2, None),
        (13.7483, 3.3, 1.49108),
        (-11.9613, d4, None),
        (12.102, 2.9, 1.49108),  # 5
        (0.0, 1.5, None),
        (0.0, 17.4, 1.49108),
        (0.0, 11.6, None),
        (20.47, 3.0, 1.49108),
        (-29.009, 15.0, None),  # 10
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def angular_magnification(opm):
    """Paraxial, for the ray through the middle of the stop, the pupil of the eye."""
    ray = opm["analysis_results"]["parax_data"].pr_ray
    return abs(float(ray[-2][1]) / float(ray[0][1]))


def focus(opm):
    """Paraxial, from the last row of the table."""
    height, slope, *_ = opm["analysis_results"]["parax_data"].ax_ray[-2]
    return -float(height) / float(slope)


out = {}
table = rows(*POSITIONS[1])
lens = build(table)
out["gamma_1"] = angular_magnification(lens)
out["dioptre"] = 1000 / focus(lens)
table = rows(*POSITIONS[2])
lens = build(table)
out["gamma_2"] = angular_magnification(lens)
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
