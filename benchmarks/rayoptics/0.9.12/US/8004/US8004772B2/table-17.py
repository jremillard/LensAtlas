"""US8004772B2/table-17: zoom lens, 8 elements, 5.118 to 23.599 mm, f/2.91 to 6.13. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d19
    1: (5.1178, 2.90501, 39.2002, 14.1, 2.4138, 4.1974, 0.410453),
    2: (11.0963, 4.68134, None, 4.7084, 9.8111, 3.3942, 0.370928),
    3: (23.5995, 6.13237, None, 0.2, 22.8264, 2.5393, 0.371991),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.57344, 7.4634e-04, 1.88232e-06, -3.37126e-06, 2.89498e-07, -9.69126e-09, 1.14218e-10),
    3: (0.0, 6.08925e-05, 2.83846e-06, -2.14698e-06, 1.72132e-07, -5.49899e-09, 6.19799e-11),
    5: (0.0, -5.98636e-04, -2.84764e-06, -8.39427e-06, 2.21918e-06, -2.87429e-07, 1.45836e-08),
    14: (0.0, -1.30794e-04, -9.53762e-06, -1.31083e-06, 1.80961e-07, -4.51916e-09, 0.0),
    15: (0.0, 1.09118e-04, -3.68938e-05, 2.09767e-06, -3.35203e-08, 5.6869e-10, 0.0),
}  # fmt: skip


def rows(d4, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.426, 1.06, (1.86, 40.6)),  # 1
        (5.727, 1.537, None),
        (8.958, 1.776, (1.99537, 20.7)),
        (17.36, d4, None),
        (5.194, 1.561, (1.80434, 40.8)),  # 5
        (377.109, 0.3, None),
        (17.421, 1.066, (1.72916, 54.7)),
        (-13.83, 0.01, (1.56732, 42.8)),
        (-13.83, 0.4, (1.76182, 26.6)),
        (4.0, 0.583, None),  # 10
        (19.733, 1.077, (1.6968, 55.5)),
        (-23.727, 0.4, None),
        (0.0, d13, None),  # 13: stop
        (-1047.513, 1.407, (1.74993, 45.4)),
        (-14.887, d15, None),  # 15
        (0.0, 0.28, (1.5168, 64.2)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, d19, None),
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
