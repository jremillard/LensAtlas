"""US9417441B2/embodiment-3: zoom lens, 12 elements, 15.651 to 32.398 mm, f/2.05 to 2.7. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d12, d15, d20, d25
    1: (15.6513, 2.05066, 27.2453, 22.8988, 10.5758, 8.1819, 10.6518, 1.3221, 12.30565),
    2: (21.0048, 2.25454, None, 10.3141, 13.674, 12.1488, 6.5828, 10.9106, 12.308104),
    3: (32.3975, 2.70347, None, 0.7991, 2.6, 18.0892, 3.3801, 28.762, 12.315225),
}

ASPHERES = {  # surface: K, A4, A6, ... A20
    3: (-0.26715, -9.64917e-05, -7.52921e-07, 2.05883e-08, -4.28244e-10, 5.59767e-12, -4.55465e-14, 2.1918e-16, -5.66296e-19, 5.89337e-22),
    4: (-0.793009, -9.79704e-05, -9.56834e-07, 3.69768e-08, -9.52954e-10, 1.5704e-11, -1.60416e-13, 9.78728e-16, -3.26243e-18, 4.56484e-21),
    19: (0.0, -1.48796e-05, -1.35579e-07, 8.94213e-10, -6.7859e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    20: (0.0, -2.25053e-06, -1.37128e-07, 9.18122e-10, 5.4405e-12, -3.65609e-13, 4.77836e-15, -2.94592e-17, 7.18888e-20, 0.0),
}  # fmt: skip


def rows(d7, d9, d12, d15, d20, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.8591, 1.2, (1.54814, 45.8)),  # 1
        (18.387, 1.0156, None),
        (12.3801, 2.6, (1.52996, 55.8)),
        (9.5638, 9.3316, None),
        (-38.7153, 1.0, (1.48749, 70.4)),  # 5
        (34.4318, 4.5541, (1.834, 37.3)),
        (-184.3683, d7, None),
        (77.5429, 3.3702, (1.48749, 70.4)),
        (-66.1055, d9, None),
        (34.8976, 3.8, (1.72916, 54.7)),  # 10
        (-62.4188, 0.8329, (1.64769, 33.8)),
        (414.7079, d12, None),
        (0.0, 2.0573, None),  # 13: stop
        (-42.017, 0.7, (1.65412, 39.7)),
        (69.8066, d15, None),  # 15
        (-22.6244, 0.7, (1.72047, 34.7)),
        (48.3121, 4.017, (1.53775, 74.7)),
        (-23.1695, 0.1504, None),
        (100.8835, 6.2865, (1.4965, 81.5)),
        (-26.659, d20, None),  # 20
        (35.914, 4.0, (1.6779, 50.7)),
        (-262.54, 0.7388, None),
        (0.0, 15.8, (1.5168, 64.2)),
        (0.0, 0.65, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
