"""US8498057B2/embodiment-3: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.2 to 6.6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.2, 42.5, 16.693, 2.88, 3.592, 0.589695),
    2: (10.3, 4.8, 21.9, 5.667, 9.796, 2.924, 0.588592),
    3: (22.7, 6.6, 10.2, 0.487, 22.853, 1.8, 0.585741),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.398e-05, -5.261e-06, 5.544e-07, -1.079e-08),
    4: (0.0, -3.253e-04, -4.045e-06, 4.373e-07, -1.304e-08),
    9: (0.0, -1.333e-03, 2.376e-05, -9.724e-06, 1.323e-07),
    10: (0.0, 3.975e-04, 2.326e-04, -3.45e-05, 2.229e-06),
    11: (0.0, 2.03e-04, 3.813e-06, -1.642e-08, 3.173e-09),
    12: (0.0, 6.001e-04, -1.21e-05, 5.22e-07, -3.568e-09),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-147.802, 0.7, (1.72916, 54.7)),  # 1
        (6.774, 1.698, None),
        (13.308, 2.021, (1.6355, 23.9)),
        (45.823, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.773, 2.487, (1.883, 40.8)),
        (-13.876, 0.6, (1.92286, 20.9)),
        (41.683, 0.1, None),
        (7.98, 1.0, (1.60641, 27.2)),
        (3.96, d10, None),  # 10
        (61.964, 1.791, (1.54358, 55.7)),
        (-11.489, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
