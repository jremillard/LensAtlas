"""US8953251B2/example-4: zoom lens, 12 elements, 5.16 to 74.61 mm, f/3.54 to 5.77. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d22, d25
    1: (5.16, 3.54, 33.14, 0.51, 5.19, 19.83, 10.82, 3.58),
    2: (12.65, 4.63, 17.03, 4.88, 2.55, 7.81, 16.16, 10.25),
    3: (74.61, 5.77, 2.97, 16.89, 0.73, 1.04, 29.23, 3.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.237193, -1.02322e-04, -1.87083e-06, 1.29457e-08, -1.54018e-09),
    14: (0.171627, -1.86911e-04, 1.30969e-06, -3.87465e-07, 2.76372e-08),
    15: (0.0, -1.36039e-05, 2.90982e-06, -4.01768e-07, 3.38589e-08),
    19: (165.06, 5.45353e-05, 2.68368e-06, -1.59015e-07, 1.74965e-08),
}  # fmt: skip


def rows(d5, d11, d13, d22, d25):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.833, 0.88, (1.84666, 23.9)),  # 1
        (19.904, 4.38, (1.48749, 70.2)),
        (-374.792, 0.06, None),
        (21.129, 2.63, (1.83481, 42.7)),
        (128.748, d5, None),  # 5
        (346.613, 0.88, (1.85135, 40.1)),
        (6.613, 3.38, None),
        (-14.185, 0.5, (1.883, 40.8)),
        (17.357, 0.19, None),
        (14.353, 2.0, (1.95906, 17.5)),  # 10
        (-72.939, d11, None),
        (0.0, 9.0, (1.834, 37.2)),
        (0.0, d13, None),
        (9.136, 2.13, (1.55332, 71.7)),
        (-58.793, 1.0, None),  # 15
        (0.0, 1.25, None),  # 16: stop
        (8.992, 0.63, (1.90366, 31.3)),
        (6.67, 1.75, None),
        (92.448, 3.25, (1.58313, 59.4)),
        (-7.058, 0.5, (1.834, 37.2)),  # 20
        (-20.616, 0.75, None),
        (0.0, d22, None),
        (11.299, 0.63, (1.7725, 49.6)),
        (8.39, 2.63, (1.48749, 70.2)),
        (59.941, d25, None),  # 25
        (0.0, 0.38, (1.51633, 64.1)),
        (0.0, 1.63, None),
        (0.0, 0.63, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
