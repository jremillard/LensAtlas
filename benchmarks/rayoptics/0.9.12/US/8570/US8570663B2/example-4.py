"""US8570663B2/example-4: zoom lens, 12 elements, 4.43 to 146.17 mm, f/1.65 to 5.18. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d15, d19, d22
    1: (4.43, 1.65, 34.09, 0.6, 25.09, 1.5, 12.35, 12.55),
    2: (45.28, 4.19, 3.79, 20.11, 5.58, 0.93, 4.59, 20.89),
    3: (63.65, 4.46, 2.7, 22.01, 3.68, 0.87, 7.13, 18.4),
    4: (146.17, 5.18, 1.18, 24.39, 1.3, 0.8, 22.47, 3.14),
}

ASPHERES = {  # surface: K, A4, A5, A6, A7, A8, A9
    16: (-1.72748, 0.0, 1.08075e-05, 0.0, 7.61553e-09, 0.0, -2.16187e-10),
    17: (0.243903, 0.0, 1.49463e-05, 0.0, -6.14761e-08, 0.0, 0.0),
    20: (-10.7912, 8.59818e-05, 0.0, -7.48089e-07, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d14, d15, d19, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.481, 1.2, (2.00069, 25.5)),  # 1
        (31.972, 5.23, (1.497, 81.5)),
        (187.248, 0.15, None),
        (37.076, 3.56, (1.59522, 67.7)),
        (168.553, 0.1, None),  # 5
        (25.151, 3.26, (1.59522, 67.7)),
        (62.156, d7, None),
        (45.423, 0.45, (2.001, 29.1)),
        (5.69, 2.92, None),
        (-33.605, 0.4, (2.001, 29.1)),  # 10
        (18.249, 0.2, None),
        (11.478, 2.48, (1.95906, 17.5)),
        (-21.679, 0.4, (1.91082, 35.3)),
        (42.431, d14, None),
        (0.0, d15, None),  # 15: stop
        (12.05, 3.62, (1.58313, 59.4)),
        (-33.774, 0.1, None),
        (19.082, 0.55, (2.001, 29.1)),
        (11.564, d19, None),
        (21.116, 3.27, (1.55332, 71.7)),  # 20
        (-11.709, 0.5, (1.94595, 18)),
        (-15.977, d22, None),
        (0.0, 3.0, (1.51633, 64.1)),
        (0.0, 1.0, None),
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
                coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
