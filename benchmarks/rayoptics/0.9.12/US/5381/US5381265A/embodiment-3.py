"""Zoom viewfinder, angular magnification 0.34 to 0.61. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 1.0  # no value depends on it

POSITIONS = {  # d4, d8
    1: (9.2281, 12.582),
    2: (4.5364, 16.0569),
    3: (1.0614, 20.7486),
}

ASPHERES = {  # surface: K, A8
    2: (-0.332, 2.2084e-07),
    8: (-0.743, 5.7063e-07),
    13: (-1.74, -5e-10),
}  # fmt: skip


def rows(d4, d8):
    """Surfaces 1 to 15: radius (0 is flat), thickness, index."""
    return [
        (290.182, 1.2, 1.5741),  # 1
        (4.9335, 1.7, None),
        (5.9881, 2.0, 1.49108),
        (12.897, d4, None),
        (7.856, 2.5, 1.49108),  # 5
        (-63.39, 1.5, None),
        (-4.8011, 2.0, 1.49108),
        (-4.5998, d8, None),
        (17.2013, 3.2, 1.49108),
        (-17.2013, 3.45, None),  # 10
        (0.0, 0.7, 1.52216),
        (0.0, 24.4, None),
        (19.03, 2.4, 1.49108),
        (-34.809, 16.0, None),
        (0.0, 0.0, None),  # 15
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
