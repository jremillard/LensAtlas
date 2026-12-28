"""US11061203B2/example-8: zoom lens, 11 elements, 12 to 39.6 mm, f/1.75 to 4.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d15, d17, d22
    1: (12.0, 1.75, 41.86, 48.96, 2.6, 1.58, 12.13),
    2: (24.12, 2.8, 24.02, 27.06, 8.48, 26.01, 3.72),
    3: (39.6, 4.1, 15.19, 5.16, 16.49, 25.52, 18.11),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.51294e-05, -7.19525e-08, -2.78685e-11, -2.8056e-12, 1.62205e-14),
    9: (0.0, -1.96741e-05, -5.25613e-08, 1.31302e-11, -1.85017e-12, 1.00084e-14),
}  # fmt: skip


def rows(d6, d15, d17, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (215.778, 2.0, (1.83481, 42.7)),  # 1
        (21.39, 11.45, None),
        (-48.017, 1.5, (1.48749, 70.2)),
        (85.153, 2.0, None),
        (52.905, 2.86, (1.89286, 20.4)),  # 5
        (176.248, d6, None),
        (0.0, 1.57, None),  # 7: stop
        (71.848, 5.41, (1.58313, 59.4)),
        (-47.799, 2.21, None),
        (20.696, 7.52, (1.497, 81.5)),  # 10
        (-73.506, 1.4, None),
        (49.609, 0.9, (1.90366, 31.3)),
        (15.856, 2.3, None),
        (35.756, 3.12, (1.497, 81.5)),
        (-49.242, d15, None),  # 15
        (-50.319, 0.8, (1.497, 81.5)),
        (27.093, d17, None),
        (27.112, 4.26, (1.83481, 42.7)),
        (188.985, 1.2, (1.68893, 31.1)),
        (21.977, 2.16, None),  # 20
        (32.586, 4.93, (1.497, 81.5)),
        (-53.147, d22, None),
        (0.0, 1.2, (1.51633, 64.1)),
        (0.0, 4.35, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
