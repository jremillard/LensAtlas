"""US8498057B2/embodiment-5: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.3 to 6.6. RayOptics 0.9.12.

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
    1: (4.7, 3.3, 42.5, 16.694, 2.88, 3.622, 0.590368),
    2: (10.3, 4.9, 21.9, 5.676, 9.796, 2.96, 0.590428),
    3: (22.7, 6.6, 10.2, 0.518, 22.879, 1.799, 0.590203),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -4.389e-06, -6.608e-06, 5.661e-07, -1.073e-08),
    4: (0.0, -2.93e-04, -5.99e-06, 4.727e-07, -1.334e-08),
    9: (0.0, -1.172e-03, 8.11e-05, -3.398e-05, 2.279e-06),
    10: (0.0, 3.265e-04, 3.387e-04, -9.067e-05, 7.777e-06),
    11: (0.0, 2.356e-04, 4.818e-06, 8.105e-08, -5.322e-09),
    12: (0.0, 6.869e-04, -1.9e-05, 1.143e-06, -2.409e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-154.675, 0.7, (1.72916, 54.7)),  # 1
        (6.745, 1.67, None),
        (12.843, 2.03, (1.6355, 23.9)),
        (41.491, d4, None),
        (0.0, 0.55, None),  # 5: stop
        (5.893, 2.39, (1.883, 40.8)),
        (-14.35, 0.7, (1.92286, 20.9)),
        (31.828, 0.1, None),
        (6.507, 1.0, (1.60641, 27.2)),
        (3.785, d10, None),  # 10
        (65.578, 1.78, (1.54358, 55.7)),
        (-11.42, d12, None),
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
