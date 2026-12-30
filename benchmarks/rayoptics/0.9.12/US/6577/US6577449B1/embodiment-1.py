"""Zoom telescope, angular magnification 5 to 10.01. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 19
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d9, d11, d18
    1: (9.21, 11.58, 1.22, 13.0),
    2: (29.98, 2.28, 10.52, 12.2),
}

ASPHERES = {  # surface: K, A4, A6
    10: (-1.0, 0.0003059, -6.489e-07),
}  # fmt: skip


def rows(d3, d9, d11, d18):
    """Surfaces 1 to 19: radius (0 is flat), thickness, index."""
    return [
        (39.066, 4.0, 1.51633),  # 1
        (-40.857, 1.5, 1.59551),
        (783.786, d3, None),
        (0.0, 34.0, 1.56883),
        (0.0, 0.5, None),  # 5
        (0.0, 30.0, 1.56883),
        (0.0, 0.5, None),
        (12.307, 2.63, 1.497),
        (37.161, d9, None),
        (-8.0, 1.2, 1.49176),  # 10
        (47.361, d11, None),
        (-65.693, 1.94, 1.58913),
        (-17.037, 10.04, None),
        (111.047, 1.2, 1.78472),
        (11.503, 6.47, 1.60311),  # 15
        (-14.92, 0.3, None),
        (20.577, 3.5, 1.6968),
        (-43.205, d18, None),
        (0.0, 0.0, None),  # 19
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
print(json.dumps(out))
