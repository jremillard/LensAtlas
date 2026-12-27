"""US9013803B2/example-2: zoom lens, 11 elements, 3.96 to 75.92 mm, f/2.83 to 6.97. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d20, d22, d24
    1: (3.96, 2.83, 38.125, 0.5, 13.485, 1.9, 1.905, 2.86),
    2: (17.36, 5.13, None, 8.05, 5.53, 4.17, 8.99, 1.46),
    3: (75.92, 6.97, None, 14.94, 0.55, 4.16, 14.94, 0.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.6628e-05, -6.24539e-08, 1.06168e-09, 0.0),
    4: (0.0, 2.3813e-05, 2.0047e-07, 6.7558e-10, 0.0),
    9: (0.0, 1.1296e-03, -6.05523e-05, 1.82682e-06, 0.0),
    10: (0.0, 3.85343e-04, -6.65161e-05, 2.19675e-06, 0.0),
    14: (0.0, -2.82961e-04, 8.19267e-06, -1.14295e-06, 0.0),
    15: (0.0, 1.29908e-03, -4.1676e-05, 3.07506e-07, 0.0),
    19: (0.0, 2.30386e-03, -2.71356e-05, -4.03388e-06, 0.0),
    20: (0.0, 4.13501e-04, 9.81893e-05, -7.26679e-06, 0.0),
    23: (0.0, -6.14257e-04, -4.63315e-05, 4.63575e-06, -1.08578e-07),
    24: (0.0, 9.39564e-04, -1.90709e-05, 1.41302e-06, 0.0),
}  # fmt: skip


def rows(d4, d12, d20, d22, d24):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.41, 0.5, (1.902, 25.1)),  # 1
        (18.176, 0.19, None),
        (12.109, 4.05, (1.497, 81.54)),
        (-43.53, d4, None),
        (-42.151, 0.4, (1.91082, 35.25)),  # 5
        (5.93, 1.6, None),
        (0.0, 6.7, (2.001, 29.13)),
        (0.0, 0.48, None),
        (-13.979, 0.5, (1.497, 81.54)),
        (9.383, 0.4, None),  # 10
        (15.609, 1.42, (1.94595, 17.98)),
        (0.0, d12, None),
        (0.0, 0.0, None),  # 13: stop
        (5.133, 2.11, (1.6779, 54.89)),
        (-16.676, 0.1, None),  # 15
        (10.46, 1.65, (1.59282, 68.63)),
        (-8.0, 0.4, (1.91082, 35.25)),
        (3.516, 0.28, None),
        (4.477, 1.68, (1.53071, 55.69)),
        (-16.826, d20, None),  # 20
        (-24.315, 0.42, (1.51742, 52.43)),
        (8.44, d22, None),
        (-132.545, 2.5, (1.53071, 55.69)),
        (-6.084, d24, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 25
        (0.0, 0.4, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
