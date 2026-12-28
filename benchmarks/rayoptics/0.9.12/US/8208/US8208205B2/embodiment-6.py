"""US8208205B2/embodiment-6: zoom lens, 5 elements, 5.15 to 14.59 mm, f/3.33 to 5.76. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11
    1: (5.15, 3.33, 36.99, 11.46, 7.38, 0.988332),
    2: (9.87, 4.54, 21.45, 3.73, 11.09, 0.985565),
    3: (14.59, 5.76, 14.89, 1.0, 14.8, 0.984299),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.750354, 6.80714e-04, 1.26025e-04, -1.22116e-05, 2.98472e-07),
    3: (0.0, 5.92022e-04, 3.81647e-05, -3.43511e-06, 7.51687e-08),
    5: (0.0, -1.22588e-03, -1.85994e-05, -2.79059e-05, 8.39605e-07),
    6: (0.0, -1.9874e-03, 2.02827e-05, 0.0, 0.0),
    9: (0.0, 6.66263e-03, 6.30092e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d9, d11):
    """Surfaces 1 to 11: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-40.42, 1.0, (1.864, 40.6)),  # 1
        (5.205, 1.6, None),
        (17.424, 1.5, (1.902, 25.1)),
        (-52.689, d4, None),
        (3.74, 1.8, (1.59201, 67)),  # 5: stop
        (-29.796, 0.1, None),
        (16.107, 1.05, (1.744, 44.8)),
        (-36.974, 0.5, (1.7552, 27.5)),
        (5.292, d9, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 10
        (0.0, d11, None),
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
