"""US10670834B2/data-5: zoom lens, 22 elements, 28 to 85 mm, f/2 to 2.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d12, d14, d20, d39
    1: (28.0, 2.0, 37.69, 1.21, 8.23, 15.1, 5.93, 16.0),
    2: (53.77, 2.6, 21.92, 19.87, 7.03, 7.21, 2.16, 28.52),
    3: (85.0, 2.88, 14.28, 29.83, 9.25, 2.01, 1.0, 41.05),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, 6.38437e-06, -6.54767e-09, 5.03273e-12, 4.72601e-15, -1.28436e-17),
    7: (0.0, 3.33989e-06, 1.62249e-08, -5.46944e-11, 3.67869e-13, 0.0),
    13: (0.0, -4.74432e-07, 1.28336e-08, 1.01212e-10, -1.86389e-13, 0.0),
    14: (0.0, -1.33263e-06, 1.40722e-08, 2.39598e-11, -6.79015e-14, 0.0),
    25: (0.0, -1.46298e-05, -1.4294e-08, 1.91882e-12, 1.64438e-13, -3.10187e-16),
    30: (0.0, -4.85063e-07, -1.64474e-08, 1.06266e-10, -2.99925e-13, 0.0),
}  # fmt: skip


def rows(d5, d12, d14, d20, d39):
    """Surfaces 1 to 39: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (193.245, 2.0, (1.84666, 23.8)),  # 1
        (81.173, 7.64, (1.72916, 54.7)),
        (496.078, 0.15, None),
        (63.271, 6.75, (1.7725, 49.6)),
        (214.252, d5, None),  # 5
        (388.501, 1.6, (1.854, 40.4)),
        (21.848, 9.0, None),
        (-53.092, 0.9, (1.90043, 37.4)),
        (27.505, 5.52, (1.85478, 24.8)),
        (117.377, 0.15, None),  # 10
        (68.76, 5.33, (1.85478, 24.8)),
        (-51.433, d12, None),
        (-31.762, 1.0, (1.76802, 49.2)),
        (-128.61, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (54.994, 1.2, (1.85478, 24.8)),
        (30.381, 8.9, (1.90043, 37.4)),
        (-122.606, 2.01, None),
        (-51.172, 1.2, (1.85478, 24.8)),
        (-92.077, d20, None),  # 20
        (35.131, 2.77, (1.59522, 67.7)),
        (41.293, 0.15, None),
        (24.76, 10.52, (1.59522, 67.7)),
        (-315.353, 0.15, None),
        (44.974, 1.4, (1.88202, 37.2)),  # 25
        (15.251, 7.77, (1.497, 81.5)),
        (44.641, 2.65, None),
        (158.589, 2.13, (1.80809, 22.8)),
        (-156.512, 1.2, (1.88202, 37.2)),
        (53.516, 1.45, None),  # 30
        (35.402, 6.26, (1.497, 81.5)),
        (-70.082, 0.15, None),
        (72.246, 1.0, (1.91082, 35.3)),
        (23.971, 9.73, (1.48749, 70.2)),
        (-257.433, 4.17, None),  # 35
        (-26.443, 1.0, (1.497, 81.5)),
        (71.744, 0.15, None),
        (62.503, 5.34, (2.00069, 25.5)),
        (-278.94, d39, None),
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
