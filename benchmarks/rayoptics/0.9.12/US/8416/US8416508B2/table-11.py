"""US8416508B2/table-11: zoom lens, 6 elements, 2.87 to 8.55 mm, f/3.5 to 6.1. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d15, d19
    1: (2.87, 3.5, 48.0, 7.219, 0.84, 2.195, 0.001746),
    2: (5.1, 4.9, 27.7, 3.408, 4.843, 2.005, 0.002588),
    3: (8.55, 6.1, 16.8, 0.13, 2.125, 8.0, 0.009441),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -2.718e-03, -1.39e-05, -5.571e-06),
    5: (0.0, -5.773e-03, 1.733e-04, 0.0),
    8: (0.0, -3.416e-03, 2.289e-04, 0.0),
    10: (0.0, -3.141e-03, -2.935e-04, -2.615e-04),
    11: (0.0, 7.032e-03, -4.106e-03, 2.001e-04),
    12: (0.0, 6.2e-04, -5.829e-03, 3.015e-04),
    13: (0.0, 4.55e-04, -2.585e-03, 3.486e-04),
    14: (0.0, -5.996e-04, -1.856e-04, -3.835e-05),
    15: (0.0, -6.259e-04, -1.493e-04, -3.316e-05),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.5, (1.58913, 61.2)),  # 1
        (4.323, 1.113, None),
        (0.0, 4.871, (1.744, 44.9)),
        (0.0, 0.192, None),
        (-56.67, 0.5, (1.54358, 55.7)),  # 5
        (4.381, 0.125, None),
        (4.534, 1.178, (1.60641, 27.2)),
        (17.866, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (3.31, 2.241, (1.497, 81.6)),  # 10
        (-4.727, 0.428, None),
        (21.963, 0.629, (1.60641, 27.2)),
        (3.585, d13, None),
        (0.0, 1.045, (1.54358, 55.7)),
        (-10.679, d15, None),  # 15
        (0.0, 4.423, (1.744, 44.9)),
        (0.0, 0.2, None),
        (0.0, 0.445, (1.5168, 64.2)),
        (0.0, d19, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
