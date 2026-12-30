"""Zoom telescope, angular magnification 5 to 10. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 20
EPD = 1.0  # no value depends on it

POSITIONS = {  # d3, d10, d12, d19
    1: (22.71, 11.17, 10.08, 13.5),
    2: (45.15, 2.21, 19.04, 11.0),
}

ASPHERES = {  # surface: K, A4, A6
    11: (-1.0, 0.0003761, -4.312e-07),
}  # fmt: skip


def rows(d3, d10, d12, d19):
    """Surfaces 1 to 20: radius (0 is flat), thickness, index."""
    return [
        (47.161, 4.0, 1.51823),  # 1
        (-48.935, 1.5, 1.60342),
        (705.736, d3, None),
        (0.0, 34.0, 1.56883),
        (0.0, 3.2, None),  # 5
        (0.0, 30.0, 1.56883),
        (0.0, 0.8, None),
        (13.39, 4.13, 1.60311),
        (-27.696, 1.0, 1.62004),
        (39.075, d10, None),  # 10
        (-8.788, 1.2, 1.49176),
        (83.392, d12, None),
        (34.822, 3.7, 1.6968),
        (-25.282, 0.3, None),
        (78.167, 1.2, 1.78472),  # 15
        (10.122, 6.0, 1.58913),
        (-25.777, 0.3, None),
        (19.414, 3.2, 1.6968),
        (-398.607, d19, None),
        (0.0, 0.0, None),  # 20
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
