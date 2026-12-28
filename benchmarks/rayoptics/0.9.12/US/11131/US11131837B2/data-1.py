"""US11131837B2/data-1: zoom lens, 15 elements, 14.42 to 27.16 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d7, d8, d23, d27
    1: (14.42, 2.06, 56.32, 28.51, 6.5, 1.15, 3.58),
    2: (19.78, 2.06, 47.56, 12.28, 2.0, 2.98, 8.46),
    3: (27.16, 2.06, 38.54, 0.2, 0.2, 4.3, 17.2),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    1: (0.0, -1.02313e-04, -1.7948e-05, 5.36476e-07, 2.4173e-09, -4.27524e-10, 1.13762e-11, 4.4007e-14, -7.00097e-15, -4.30405e-16, 2.00332e-17, 7.83767e-21, -3.42565e-21, -1.71246e-22, 3.27732e-24),
    2: (-0.649173, -1.03105e-04, -2.56232e-05, 1.06161e-06, -5.7066e-08, 1.83806e-10, 2.11114e-11, 2.88168e-13, 5.72153e-14, -2.62918e-15, -1.3942e-16, -4.12693e-18, 3.5276e-19, 9.44822e-21, -4.6031e-22),
    3: (-1872.17, 0.0, -1.3043e-05, 0.0, -7.57683e-09, 0.0, 8.84942e-11, 0.0, -4.30447e-14, 0.0, -2.5e-16, 0.0, 4.06665e-19, 0.0, -1.86494e-22),
    4: (10.0841, 0.0, -1.11052e-05, 0.0, 3.40378e-09, 0.0, 9.83394e-11, 0.0, -1.7853e-13, 0.0, 2.79102e-16, 0.0, -3.60461e-19, 0.0, 5.09673e-23),
    9: (-1.14384, 0.0, -1.54183e-07, 0.0, 2.15332e-09, 0.0, -4.94228e-11, 0.0, 2.33122e-13, 0.0, -4.32007e-16, 0.0, 0.0, 0.0, 0.0),
    15: (1.59731, 0.0, -1.07031e-05, 0.0, -2.3138e-10, 0.0, -5.76138e-11, 0.0, 2.05986e-13, 0.0, -6.14996e-16, 0.0, 0.0, 0.0, 0.0),
    26: (-67.5894, 0.0, -3.1585e-05, 0.0, 7.17207e-08, 0.0, -5.82007e-10, 0.0, 2.41481e-12, 0.0, -4.76753e-15, 0.0, 0.0, 0.0, 0.0),
    27: (0.0838581, 0.0, -9.52121e-06, 0.0, 5.87164e-08, 0.0, -4.63121e-10, 0.0, 1.80935e-12, 0.0, -3.1052e-15, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d8, d23, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.791, 3.65, (1.6779, 54.9)),  # 1
        (15.611, 18.75, None),
        (-594.51, 2.0, (1.9027, 31)),
        (75.786, 6.93, None),
        (-81.443, 1.7, (1.59522, 67.7)),  # 5
        (32.296, 11.87, (1.91082, 35.3)),
        (-228.429, d7, None),
        (0.0, d8, None),
        (38.619, 4.04, (1.95375, 32.3)),
        (64.46, 3.74, None),  # 10
        (0.0, 6.76, None),  # 11: stop
        (514.154, 1.5, (1.76182, 26.5)),
        (25.619, 5.79, (1.53775, 74.7)),
        (112.457, 0.2, None),
        (31.918, 8.05, (1.43875, 94.7)),  # 15
        (-69.228, 0.2, None),
        (0.0, 0.0, None),
        (41.378, 6.96, (2.00069, 25.5)),
        (-61.749, 1.0, (1.59551, 39.2)),
        (23.778, 1.52, None),  # 20
        (31.862, 9.33, (1.497, 81.5)),
        (-18.596, 1.0, (1.85896, 22.7)),
        (-49.281, d23, None),
        (-44.362, 2.72, (1.95906, 17.5)),
        (-28.947, 0.43, None),  # 25
        (-137.371, 0.8, (1.9027, 31)),
        (32.527, d27, None),
        (82.868, 9.51, (1.497, 81.5)),
        (-44.803, 16.13, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
