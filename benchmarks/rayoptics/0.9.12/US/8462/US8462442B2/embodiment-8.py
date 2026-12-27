"""US8462442B2/embodiment-8: zoom lens, 8 elements, 6.457 to 42.247 mm, f/3.48 to 6. RayOptics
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
STOP = 8

POSITIONS = {  # focal length, F-number, half field, d3, d7, d13, d15, d17
    1: (6.4574, 3.48441, 33.6859, 0.5, 16.3104, 3.9153, 6.1642, 0.497335),
    2: (16.4608, 4.02826, None, 10.648, 5.0694, 4.5004, 8.6099, 0.538244),
    3: (42.2472, 6.00338, None, 18.2636, 1.45, 18.5216, 2.6566, 0.503387),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -8.74359e-06, 1.89171e-06, -3.03762e-08, 2.2923e-10),
    5: (-2.22889, 1.1513e-03, -6.7293e-06, 1.43705e-07, 1.84035e-09),
    9: (-0.326605, -5.392e-05, 2.26478e-05, -6.40369e-06, 6.2239e-07),
    14: (0.0, 4.98088e-05, 5.35934e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d7, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.31477, 0.7, (2.00069, 25.5)),  # 1
        (15.00954, 3.0, (1.7725, 49.6)),
        (134.0089, d3, None),
        (-74.12426, 0.95, (1.85976, 40.6)),
        (5.74093, 1.4746, None),  # 5
        (8.22686, 1.7, (2.14422, 17.5)),
        (12.83109, d7, None),
        (0.0, 0.0, None),  # 8: stop
        (4.91431, 2.6, (1.80139, 45.4)),
        (12.75399, 0.5, (1.92286, 20.9)),  # 10
        (4.33893, 0.5, None),
        (11.87953, 1.5, (1.8042, 46.5)),
        (-41.92985, d13, None),
        (18.4742, 1.7, (1.8061, 40.7)),
        (-157.5394, d15, None),  # 15
        (0.0, 1.0, (1.5168, 64.2)),
        (0.0, d17, None),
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
