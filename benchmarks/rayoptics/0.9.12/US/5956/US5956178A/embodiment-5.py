"""Zoom viewfinder, angular magnification 0.5 to 1.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 1.0  # no value depends on it

POSITIONS = {  # d2, d4, d6
    1: (11.15878, 1.27227, 14.30072),
    2: (6.1814, 3.89338, 16.657),
    3: (2.3452, 10.0798, 14.30673),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14, A16
    2: (-1.6022, 0.00011798, -7.237e-05, 8.5929e-06, -3.5084e-07, 0.0, 0.0, 0.0),
    3: (-3.1612, 4.4967e-05, -2.7184e-06, -7.7524e-07, -6.1964e-08, -2.3853e-09, 3.8816e-10, -4.1806e-12),
    4: (-0.3833, 6.4698e-06, 3.6147e-05, -4.4753e-06, 1.0384e-07, 0.0, 0.0, 0.0),
    7: (-3.5, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-6.8607, 8.8139e-06, -4.3212e-07, 1.7795e-09, 1.1569e-11, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d2, d4, d6):
    """Surfaces 1 to 17: radius (0 is flat), thickness, index."""
    return [
        (-13.9013, 1.0, 1.58518),  # 1
        (13.4056, d2, None),
        (8.7832, 2.8, 1.49108),
        (-8.4943, d4, None),
        (-25.5385, 1.0, 1.58518),  # 5
        (25.2715, d6, None),
        (12.5173, 3.0, 1.49108),
        (-35.895, 6.978, None),
        (0.0, 1.0, 1.52216),
        (0.0, 7.8, None),  # 10
        (0.0, 18.6, 1.525),
        (0.0, 0.1, None),
        (22.0718, 4.0, 1.49108),
        (-18.9403, 0.5, None),
        (8.2403, 2.9, 1.58518),  # 15
        (6.8958, 12.0, None),
        (0.0, 0.0, None),  # 17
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
table = rows(*POSITIONS[3])
lens = build(table)
out["gamma_3"] = angular_magnification(lens)
print(json.dumps(out))
