"""US8018659B2/example-1: zoom lens, 12 elements, 6.05 to 29.96 mm, f/3.59 to 5.9. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d21
    1: (6.04963, 3.5859, 38.6, 0.60022, 8.8682, 6.80942, 4.27905, 5.04621),
    2: (13.53497, 3.8812, 15.7, 5.80542, 3.66202, 5.86043, 4.49257, 5.78484),
    3: (29.95969, 5.9, 7.2, 8.07375, 1.39477, 1.19818, 12.93804, 1.99849),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3283, -4.4e-06, 6.0678e-08, -8.9615e-10),
    10: (-0.8898, -9.6527e-06, 5.433e-06, -8.3037e-08),
    15: (-0.5934, -5.4855e-05, 4.0626e-06, 3.1128e-07),
    16: (-0.7623, 4.8992e-04, -2.6005e-06, 4.3095e-07),
    20: (-0.7181, 2.4448e-04, -9.1778e-06, -3.281e-07),
    22: (3.5846, -3.4288e-04, 1.1625e-05, 1.7829e-07),
}  # fmt: skip


def rows(d8, d13, d14, d19, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 1.0, (2.14352, 17.77)),  # 1
        (17.7707, 1.7, None),
        (0.0, 9.8, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (36.7977, 1.8, (1.7432, 49.34)),  # 5
        (-26.1139, 0.15, None),
        (18.0524, 1.8, (1.8061, 40.92)),
        (-225.8693, d8, None),
        (-26.0381, 0.5, (1.83481, 42.71)),
        (12.3297, 1.1, None),  # 10
        (-15.8199, 0.5, (1.8061, 40.92)),
        (9.1954, 1.5, (1.94595, 17.98)),
        (175.498, d13, None),
        (0.0, d14, None),  # 14: stop
        (6.2983, 2.5, (1.83481, 42.71)),  # 15
        (-20.9769, 0.15, None),
        (11.8057, 1.6, (1.6968, 55.53)),
        (-25.4996, 0.5, (2.00069, 25.46)),
        (4.4488, d19, None),
        (13.7404, 1.6, (1.5254, 56.25)),  # 20
        (-285.2486, d21, None),
        (-36.6327, 0.6, (2.14352, 17.77)),
        (42.8739, 2.0, (1.51633, 64.14)),
        (-9.1931, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 25
        (0.0, 0.9996, None),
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
