"""US8576492B2/embodiment-6: zoom lens, 14 elements, 4.45 to 73.302 mm, f/3.44 to 6.14. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d27
    1: (4.45, 3.44047, 44.8967, 0.3, 19.2741, 2.4026, 5.4497, 0.498874),
    2: (18.0951, 4.99381, None, 12.5338, 6.3027, 10.8191, 3.9262, 0.494472),
    3: (73.3017, 6.13817, None, 24.2209, 0.8571, 13.5974, 6.1058, 0.452782),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    7: (0.0, -3.23786e-04, 3.66448e-05, -1.06013e-06, 1.00154e-08, 0.0, 0.0, 0.0),
    8: (0.0, -4.75344e-04, -1.50151e-05, 8.86557e-06, -7.66806e-07, 3.85951e-08, -8.58029e-10, 1.55704e-12),
    14: (0.0, -6.1761e-04, -1.27913e-05, -5.01159e-06, 3.57293e-07, -3.16898e-08, 0.0, 0.0),
    15: (0.0, -2.21972e-04, -1.71845e-05, -3.42507e-06, 1.05513e-07, -1.50385e-08, 0.0, 0.0),
    24: (0.0, 1.1428e-04, 1.52328e-05, -2.82688e-06, 1.17459e-07, -3.65809e-09, 0.0, 0.0),
    25: (0.0, 5.10887e-04, -1.82374e-05, -5.43331e-07, -2.93424e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d21, d23, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (39.2525, 0.75, (1.84666, 23.8)),  # 1
        (26.1645, 0.01, (1.56732, 42.8)),
        (26.1645, 2.7677, (1.497, 81.6)),
        (-665.8708, 0.15, None),
        (24.0701, 1.8293, (1.618, 63.4)),  # 5
        (70.0862, d6, None),
        (81.2486, 0.3, (1.8047, 41)),
        (5.3648, 3.4849, None),
        (-8.4164, 0.3, (1.7725, 49.6)),
        (673.4142, 0.4216, None),  # 10
        (31.113, 1.1424, (1.94595, 18)),
        (-31.113, d12, None),
        (0.0, 0.3, None),  # 13: stop
        (8.1262, 1.8734, (1.58332, 59.1)),
        (-15.3868, 0.9851, None),  # 15
        (8.6345, 1.8016, (1.5168, 64.2)),
        (-27.6469, 0.01, (1.56732, 42.8)),
        (-27.6469, 0.3, (1.90366, 31.3)),
        (6.4118, 0.4596, None),
        (20.1994, 1.1191, (1.5431, 56)),  # 20
        (-13.8801, d21, None),
        (67.4769, 0.3, (1.83481, 42.7)),
        (12.0436, d23, None),
        (9.1715, 1.8818, (1.5431, 56)),
        (-164.3047, 3.6407, None),  # 25
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d27, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
