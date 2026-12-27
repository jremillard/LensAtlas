"""US11314065B2/example-3: zoom lens, 16 elements, 6.19 to 259.96 mm, f/2.88 to 4.63. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d21, d23, d31
    1: (6.19, 2.88, 36.1, 1.45, 63.79, 16.04, 3.99, 4.39, 15.7),
    2: (42.07, 4.11, None, 45.06, 20.18, 1.5, 1.36, 11.13, 26.14),
    3: (259.96, 4.63, None, 63.74, 1.49, 1.5, 0.76, 33.24, 4.61),
}

ASPHERES = {  # surface: K, A4
    16: (-0.526702, -6.72646e-06),
    17: (0.0, 9.13258e-06),
}  # fmt: skip


def rows(d7, d14, d15, d21, d23, d31):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (149.713, 1.27, (1.8919, 37.1)),  # 1
        (74.283, 8.05, (1.43875, 94.9)),
        (-613.897, 0.17, None),
        (76.249, 5.48, (1.43875, 94.9)),
        (604.53, 0.17, None),  # 5
        (60.064, 6.04, (1.43875, 94.9)),
        (303.867, d7, None),
        (-190.063, 0.73, (1.83481, 42.7)),
        (14.774, 5.66, None),
        (-38.001, 2.07, (1.963, 24.1)),  # 10
        (-20.784, 0.73, (1.804, 46.5)),
        (44.104, 0.55, None),
        (29.629, 2.51, (1.963, 24.1)),
        (216.592, d14, None),
        (0.0, d15, None),  # 15: stop
        (10.649, 3.11, (1.55332, 71.7)),
        (-232.295, 1.97, None),
        (17.694, 1.15, (1.8919, 37.1)),
        (9.263, 0.89, None),
        (26.124, 1.79, (1.651, 56.2)),  # 20
        (19.188, d21, None),
        (21.571, 2.12, (1.48749, 70.2)),
        (26.476, d23, None),
        (24.332, 1.32, (1.6968, 55.5)),
        (114.197, 1.21, None),  # 25
        (-18.585, 0.59, (1.60342, 38)),
        (30.13, 0.17, None),
        (30.969, 2.69, (1.48749, 70.2)),
        (-21.93, 0.17, None),
        (53.662, 1.83, (1.59522, 67.7)),  # 30
        (-38.222, d31, None),
        (0.0, 0.92, (1.51633, 64.1)),
        (0.0, 1.69, None),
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
    # From surface 31, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[30:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
