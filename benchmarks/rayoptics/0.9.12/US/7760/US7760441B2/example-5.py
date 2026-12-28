"""US7760441B2/example-5: zoom lens, 8 elements, 6.45 to 31 mm, f/3.79 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.45, 3.79, 32.39, 0.41, 8.66, 2.9, 4.23),
    2: (9.27, 4.79, 23.54, 0.86, 6.64, 7.85, 3.34),
    3: (13.88, 5.17, 15.57, 4.31, 4.22, 8.55, 4.88),
    4: (20.72, 5.58, 10.36, 8.42, 3.41, 11.03, 3.35),
    5: (31.0, 6.0, 7.04, 10.94, 1.4, 12.71, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.699, 1.05001e-05, 2.42963e-07, -7.69542e-09, 7.49949e-11),
    4: (-69.107, 5.61318e-04, -5.30874e-06, -2.51447e-11, 5.53612e-10),
    5: (0.582, 2.12517e-03, -9.16715e-05, 6.17676e-06, -1.0811e-07),
    10: (-3.923, 1.44736e-03, -1.82223e-04, 7.71523e-07, 9.49597e-10),
    11: (7.044, 8.61437e-04, -3.74264e-05, 4.81879e-07, 4.53288e-10),
    14: (-72.49, 1.08141e-03, -3.8714e-05, 1.17932e-06, -1.71402e-08),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.211, 0.7, (1.84666, 23.78)),  # 1
        (13.442, 3.13, (1.58313, 59.38)),
        (-46.093, d3, None),
        (-15.712, 0.7, (1.52542, 55.78)),
        (8.621, 2.28, None),  # 5
        (-7.277, 0.54, (1.67003, 47.23)),
        (33.92, 1.23, (1.92286, 18.9)),
        (-29.978, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (5.354, 2.5, (1.58313, 59.38)),  # 10
        (-9.544, 0.5, None),
        (6.757, 1.33, (1.92286, 18.9)),
        (3.468, d13, None),
        (20.341, 2.45, (1.52542, 55.78)),
        (-16.411, d15, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.59, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
