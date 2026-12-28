"""US12360349B2/example-5: zoom lens, 15 elements, 10.01 to 17.46 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d10, d16, d22, d24
    1: (10.01, 4.12, 62.21, 17.19, 4.12, 2.25, 1.87),
    2: (13.19, 4.12, 56.59, 8.71, 4.25, 2.05, 6.3),
    3: (17.46, 4.12, 51.1, 1.26, 3.59, 4.03, 9.35),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.24565e-05, 5.68163e-08, -2.01033e-10, 3.35836e-13, -2.74725e-16, 9.91063e-20),
    2: (-2.52394, 1.78595e-05, 2.50128e-08, 6.71921e-10, -3.64716e-12, 7.84554e-15, -5.3766e-18),
    25: (0.0, -4.43508e-05, -2.47613e-07, 1.39096e-09, -1.53227e-11, 3.30746e-14, 0.0),
}  # fmt: skip


def rows(d10, d16, d22, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (224.242, 2.9, (1.72916, 54.7)),  # 1
        (36.428, 6.51, None),
        (33.747, 1.4, (1.883, 40.8)),
        (16.495, 9.51, None),
        (138.399, 1.3, (1.72916, 54.7)),  # 5
        (19.606, 4.29, None),
        (-89.955, 1.3, (1.497, 81.5)),
        (23.079, 0.2, None),
        (22.235, 5.09, (1.6532, 33.2)),
        (-83.621, d10, None),  # 10
        (0.0, 1.23, None),  # 11: stop
        (18.738, 1.0, (1.98612, 16.5)),
        (13.892, 6.96, (1.59061, 62.5)),
        (-12.577, 1.0, (1.90043, 37.4)),
        (23.254, 4.18, (1.8081, 22.8)),  # 15
        (-23.916, d16, None),
        (15.935, 1.2, (2.0509, 26.9)),
        (12.035, 8.85, (1.497, 81.5)),
        (-114.197, 0.15, None),
        (30.9, 1.2, (1.95375, 32.3)),  # 20
        (12.473, 8.19, (1.43875, 94.7)),
        (-29.081, d22, None),
        (-16.893, 1.0, (1.72916, 54.7)),
        (-25.855, d24, None),
        (-26.052, 1.5, (1.7725, 49.6)),  # 25
        (-45.917, 12.36, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
