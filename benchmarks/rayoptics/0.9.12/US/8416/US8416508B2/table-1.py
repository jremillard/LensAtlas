"""US8416508B2/table-1: zoom lens, 6 elements, 3.7 to 10.5 mm, f/3.6 to 6.2. RayOptics 0.9.12.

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
    1: (3.7, 3.6, 46.7, 7.844, 1.925, 3.034, -0.002633),
    2: (6.2, 4.7, 26.8, 3.882, 5.235, 3.686, -0.004996),
    3: (10.5, 6.2, 15.5, 0.399, 1.511, 10.893, -0.008004),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0, -1.22e-04, 7.494e-04, -3.556e-05),
    6: (0.0, -8.9e-03, 1.065e-03, 1.783e-04),
    7: (0.0, -8.024e-03, -5.216e-05, 1.562e-04),
    8: (0.0, -6.41e-04, -3.196e-04, 0.0),
    10: (0.0, -2.452e-03, -1.878e-04, -4.828e-05),
    11: (0.0, 6.138e-03, -9.375e-04, 4.318e-05),
    12: (0.0, 1.29e-03, -9.876e-05, -1.281e-05),
    13: (0.0, -1.409e-04, 1.214e-03, -9.921e-05),
    14: (0.0, -1.135e-04, -1.085e-04, 1.058e-05),
    15: (0.0, -3.201e-04, -1.047e-04, 6.83e-06),
}  # fmt: skip


def rows(d8, d13, d15, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-98.451, 0.5, (1.8042, 46.5)),  # 1
        (5.41, 0.75, None),
        (0.0, 4.27, (1.744, 44.9)),
        (0.0, 0.1, None),
        (-161.191, 0.5, (1.54358, 55.7)),  # 5
        (4.317, 0.18, None),
        (4.266, 1.17, (1.60641, 27.2)),
        (29.231, d8, None),
        (0.0, 0.0, None),  # 9: stop
        (3.644, 2.0, (1.4971, 81.6)),  # 10
        (-4.88, 0.68, None),
        (229.861, 0.6, (1.60641, 27.2)),
        (3.973, d13, None),
        (18.616, 1.04, (1.54358, 55.7)),
        (-48.041, d15, None),  # 15
        (0.0, 4.0, (1.744, 44.9)),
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
