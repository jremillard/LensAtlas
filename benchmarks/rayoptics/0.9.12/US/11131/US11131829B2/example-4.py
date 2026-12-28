"""US11131829B2/example-4: zoom lens, 18 elements, 18.52 to 130.97 mm, f/3.4 to 5.88. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d24, d32
    1: (18.52, 3.4, 36.42, 0.89, 18.03, 3.81, 2.26, 10.93),
    2: (49.19, 4.74, 15.52, 16.95, 6.11, 2.56, 3.51, 25.03),
    3: (130.97, 5.88, 5.95, 34.25, 1.0, 4.87, 1.2, 37.77),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 1.48583e-05, -2.61475e-08, 2.16828e-10, 2.78779e-13),
    14: (0.0, -3.17509e-07, 1.88412e-07, -2.68426e-09, 1.49908e-11),
    15: (0.0, 1.06856e-05, 2.10923e-07, -3.1559e-09, 1.77518e-11),
    22: (0.0, 3.16443e-05, 1.86714e-07, -7.26255e-09, 7.76031e-11),
    23: (0.0, -2.76218e-05, 1.71253e-07, -1.56065e-08, 1.81299e-10),
}  # fmt: skip


def rows(d5, d13, d22, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (100.47, 1.5, (1.95375, 32.3)),  # 1
        (44.988, 6.46, (1.497, 81.5)),
        (-394.474, 0.15, None),
        (42.255, 5.33, (1.6968, 55.5)),
        (309.974, d5, None),  # 5
        (167.105, 1.4, (1.8322, 40.1)),
        (12.387, 5.28, None),
        (-19.98, 1.0, (1.91082, 35.3)),
        (84.233, 0.15, None),
        (37.035, 4.53, (1.89286, 20.4)),  # 10
        (-22.741, 1.65, None),
        (-14.585, 0.9, (2.001, 29.1)),
        (-22.893, d13, None),
        (26.286, 2.29, (1.58313, 59.4)),
        (852.907, 2.15, None),  # 15
        (0.0, 1.35, None),  # 16: stop
        (19.531, 8.63, (1.57099, 50.8)),
        (-86.468, 0.8, (1.91082, 35.3)),
        (24.707, 1.2, None),
        (16.065, 1.0, (1.84666, 23.9)),  # 20
        (10.861, 3.61, (1.58313, 59.4)),
        (-48.371, d22, None),
        (17.529, 2.36, (1.4971, 81.6)),
        (563.712, d24, None),
        (37.745, 0.7, (1.804, 46.6)),  # 25
        (12.672, 3.87, None),
        (-18.981, 4.21, (1.5927, 35.3)),
        (-8.481, 0.8, (1.7725, 49.6)),
        (-35.114, 0.15, None),
        (31.177, 5.32, (1.5927, 35.3)),  # 30
        (-29.29, 0.9, (1.91082, 35.3)),
        (-89.126, d32, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=1):
        sm.add_surface([radius, thickness, *(glass or ())])
        if number == STOP:
            sm.set_stop()
        if number in ASPHERES:
            conic, *terms = ASPHERES[number]
            sm.ifcs[sm.cur_surface].profile = EvenPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, *terms],  # starts with r^2
            )
    opm.update_model()
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


def chief_ray_height(opm):
    """Height at the image, not a number if the ray is lost or misses the center of the stop."""
    fld = opm["optical_spec"]["fov"].fields[1]
    try:
        fld.aim_info = trace.aim_chief_ray(opm, fld, WAVELENGTH)
        ray, _, _ = trace.trace_base(opm, [0.0, 0.0], fld, WAVELENGTH)
    except TraceError:
        return math.nan
    pupil = abs(opm["analysis_results"]["parax_data"].fod.enp_radius)
    aimed = abs(float(ray[STOP][0][1])) < 1e-3 * pupil
    return abs(float(ray[-1][0][1])) if aimed else math.nan


out = {}
for position, (focal, f_number, angle, *spaces) in POSITIONS.items():
    table = rows(*spaces)
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
