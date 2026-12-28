"""US8854504B2/example-1: zoom lens, 9 elements, 18.54 to 53.94 mm, f/3.6 to 5.88. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d8, d12, d14, d18
    1: (18.54, 3.6, 36.39, 22.95, 9.24, 3.27, 13.45, 19.62),
    2: (31.42, 4.16, 23.5, 8.02, 8.4, 9.94, 6.79, 29.86),
    3: (53.94, 5.88, 14.21, 1.4, 4.24, 14.44, 2.28, 48.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.3254e-05, -6.53558e-10, -5.17941e-11, 0.0),
    14: (0.0, -7.07988e-07, -2.40702e-07, 4.17993e-09, 0.0),
    16: (0.0, 3.24846e-05, 2.27137e-07, -2.19196e-09, 1.49756e-11),
}  # fmt: skip


def rows(d6, d8, d12, d14, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (61.404, 1.3, (1.804, 46.6)),  # 1
        (15.798, 5.57, None),
        (-69.171, 1.1, (1.7725, 49.6)),
        (47.063, 0.33, None),
        (27.077, 2.8, (1.92286, 20.9)),  # 5
        (63.057, d6, None),
        (37.271, 2.6, (1.58313, 59.4)),
        (-109.442, d8, None),
        (24.139, 0.8, (1.84666, 23.8)),
        (14.164, 3.4, (1.64, 60.1)),  # 10
        (-63.859, 2.0, None),
        (0.0, d12, None),  # 12: stop
        (132.978, 1.8, (1.55332, 71.7)),
        (23.572, d14, None),
        (-64.653, 1.2, (1.58306, 30.2)),  # 15
        (-73.213, 0.3, None),
        (24.508, 2.2, (1.58313, 59.4)),
        (47.729, d18, None),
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
