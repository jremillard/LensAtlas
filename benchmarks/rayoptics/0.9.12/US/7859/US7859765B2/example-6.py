"""US7859765B2/example-6: zoom lens, 8 elements, 6.46 to 18.61 mm, f/3.45 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d6, d9, d14, d16
    1: (6.46, 3.45, 33.47, 0.4, 14.41, 3.66, 8.99),
    2: (10.9, 4.46, None, 3.35, 6.73, 5.05, 12.35),
    3: (18.61, 6.0, None, 1.58, 1.8, 12.41, 11.69),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.322, 5.65948e-05, 4.01499e-06, -2.16394e-07, 4.03005e-09),
    5: (0.0, -2.48024e-04, -7.10601e-06, -1.45377e-06, 0.0),
    6: (20.718, -4.65244e-05, 1.26188e-05, -2.70762e-06, 1.11238e-07),
    9: (0.0, 5.80216e-06, 3.86474e-08, 1.43464e-08, 1.16997e-09),
    11: (0.0, -6.65874e-05, 5.13875e-06, -4.6009e-08, 0.0),
    14: (0.0, 1.23863e-03, 2.47834e-05, 5e-06, 0.0),
    15: (0.0, -1.1479e-04, 3.62905e-05, -4.29689e-06, 1.8988e-07),
}  # fmt: skip


def rows(d6, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.7, (1.85135, 40.1)),  # 1
        (8.726, 1.27, None),
        (0.0, 6.1, (1.883, 40.76)),
        (0.0, 0.2, None),
        (39.249, 1.5, (1.80139, 45.45)),  # 5
        (-20.113, d6, None),
        (-14.379, 0.8, (1.883, 40.76)),
        (10.498, 1.54, (1.82114, 24.06)),
        (-115.856, d9, None),
        (0.0, -0.5, None),  # 10: stop
        (5.585, 2.3, (1.58313, 59.38)),
        (6.528, 0.6, (1.84666, 23.78)),
        (4.297, 2.5, (1.59201, 67.02)),
        (-231.788, d14, None),
        (-37.172, 1.0, (1.52542, 55.78)),  # 15
        (-3936.644, d16, None),
        (0.0, 0.5, (1.53996, 59.45)),
        (0.0, 0.27, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.24, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
