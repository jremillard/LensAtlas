"""US8514495B2/table-5: zoom lens, 6 elements, 3.01 to 8.63 mm, f/3.5 to 5.9. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d11, d13
    1: (3.01, 3.5, 42.7, 7.523, 1.962, 1.3113, 1.004606),
    2: (5.06, 4.6, 26.2, 3.751, 5.776, 1.269, 1.004941),
    3: (8.63, 5.9, 15.4, 0.3, 0.997, 9.499, 1.004897),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 2.39e-03, 4.593e-04, -5.055e-05, 9.365e-06),
    4: (0.0, -8.829e-04, 1.191e-04, 4.734e-05, -7.808e-06),
    6: (0.0, -3.801e-03, 0.0, 0.0, 0.0),
    7: (0.0, 1.078e-03, 0.0, 0.0, 0.0),
    10: (0.0, -5.986e-03, 1.289e-03, -3.152e-05, 0.0),
    11: (0.0, -6.037e-03, 8.594e-04, 1.647e-05, 0.0),
}  # fmt: skip


def rows(d4, d9, d11, d13):
    """Surfaces 1 to 13: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-516.136, 0.5, (1.6968, 55.5)),  # 1
        (2.884, 1.112, None),
        (10.314, 4.347, (1.63548, 23.9)),
        (84.904, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.821, 2.744, (1.55332, 71.7)),
        (-4.935, 0.4, None),
        (10.113, 0.672, (1.60641, 27.2)),
        (3.454, d9, None),
        (0.0, 0.996, (1.54358, 55.7)),  # 10
        (-15.651, d11, None),
        (12.565, 4.423, (1.60641, 27.2)),
        (10.0, d13, None),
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
