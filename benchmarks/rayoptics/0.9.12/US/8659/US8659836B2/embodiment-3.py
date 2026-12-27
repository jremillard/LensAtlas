"""US8659836B2/embodiment-3: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.49, 3.64052, 40.7393, 17.0263, 2.0982, 6.5149, 14.198329),
    2: (24.2333, 5.30524, None, 6.6402, 6.5958, 7.2075, 14.198044),
    3: (40.5305, 5.82465, None, 0.6, 13.449, 9.288, 14.197644),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -3.06801e-05, -4.39134e-07, 0.0, 0.0),
    3: (0.0, 8.56489e-05, -3.01545e-06, 8.96551e-08, -9.28937e-10),
    4: (0.0, 6.83135e-05, -2.9748e-06, 8.0098e-08, -8.80025e-10),
    7: (0.0, -4.46329e-05, 1.75922e-08, -1.42462e-09, -1.21765e-09),
    8: (0.0, 4.28143e-05, -7.46372e-08, -9.68814e-09, -1.12675e-09),
    15: (0.0, 1e-04, -1.1484e-05, 2.92734e-07, -2.72603e-09),
    16: (0.0, 1.2126e-04, -1.19724e-05, 2.12051e-07, -1.09962e-09),
    17: (0.0, 7.88014e-05, -1.03845e-06, 1.2438e-08, -9.13702e-11),
    18: (0.0, 5.73332e-05, -1.14586e-06, 1.46635e-08, -1.02358e-10),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.2923, 0.8, (1.854, 40.4)),  # 1
        (8.676, 5.4016, None),
        (-16.2072, 0.5, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (22.1946, 1.1955, (1.94595, 18)),  # 5
        (41.05, d6, None),
        (11.8979, 2.0164, (1.772, 50)),
        (-1000.0, 1.0, None),
        (0.0, 2.0005, None),  # 9: stop
        (25.4149, 0.6097, (1.90366, 31.3)),  # 10
        (7.3431, 2.7245, (1.497, 81.6)),
        (-32.7694, 1.5, None),
        (35.2057, 1.2, (1.58144, 40.9)),
        (-84.8164, d14, None),
        (88.4075, 0.4, (1.772, 50)),  # 15
        (10.6815, d16, None),
        (43.3666, 3.1821, (1.772, 50)),
        (-62.7682, d18, None),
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
