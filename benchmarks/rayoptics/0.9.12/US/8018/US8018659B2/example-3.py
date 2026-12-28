"""US8018659B2/example-3: zoom lens, 12 elements, 6.055 to 29.959 mm, f/3.06 to 5.9. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d17, d19
    1: (6.05491, 3.0554, 36.6, 0.59584, 10.03824, 9.95642, 3.15969, 5.37101),
    2: (13.5341, 4.2313, 16.0, 5.29416, 5.33157, 5.35436, 7.87787, 5.25294),
    3: (29.95934, 5.9, 7.2, 9.235, 1.39909, 1.19839, 15.28821, 2.0007),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0593, 8.2003e-06, 1.681e-08, -3.756e-10),
    8: (-0.9593, 1.8122e-04, -5.2384e-06, 5.9665e-07),
    13: (-0.6152, 5.6835e-05, -5.1648e-06, 3.7552e-07),
    14: (-0.1858, 3.0748e-04, -7.5365e-06, 4.0155e-07),
    18: (0.0181, -9.9657e-05, 4.9173e-06, -1.8905e-06),
    20: (0.2476, -2.7484e-04, 2.0109e-05, 5.374e-07),
}  # fmt: skip


def rows(d6, d11, d12, d17, d19):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.4822, 1.0, (1.94595, 17.98)),  # 1
        (10.7172, 3.3, None),
        (0.0, 11.5, (1.7725, 49.6)),
        (-41.1907, 0.2, None),
        (21.9544, 2.8, (1.7432, 49.34)),  # 5
        (-33.1, d6, None),
        (65.5477, 0.5, (1.83481, 42.71)),
        (11.1363, 1.5, None),
        (-13.5808, 0.5, (1.8061, 40.92)),
        (14.964, 1.7, (1.94595, 17.98)),  # 10
        (-189.2732, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.7357, 2.5, (1.83481, 42.71)),
        (-31.0488, 0.15, None),
        (11.3642, 1.3625, (1.6968, 55.53)),  # 15
        (-469.2304, 0.5, (2.00069, 25.46)),
        (5.9089, d17, None),
        (11.377, 1.6, (1.5254, 56.25)),
        (35.1726, d19, None),
        (-16.1163, 0.6, (2.14352, 17.77)),  # 20
        (62.3403, 2.0, (1.51633, 64.14)),
        (-8.4687, 1.0, None),
        (0.0, 0.8675, (1.51633, 64.14)),
        (0.0, 1.2996, None),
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
