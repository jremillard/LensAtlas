"""US9052496B2/example-7: zoom lens, 12 elements, 14.294 to 97.915 mm, f/3.9 to 6. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d18, d20
    1: (14.294, 3.9, 38.0, 0.679, 11.074, 3.543, 1.205, 4.273),
    2: (35.011, 5.5, None, 16.881, 6.361, 1.0, 3.937, 12.87),
    3: (97.915, 6.0, None, 36.839, 1.0, 1.0, 5.481, 18.844),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -3.4799e-04, 8.8145e-06, -1.3878e-07, 1.2747e-09, 0.0),
    9: (0.0, -3.3105e-04, 9.8427e-06, -1.6282e-07, 1.591e-09, 0.0),
    13: (0.0, -4.5382e-05, -8.8847e-07, 6.3227e-09, 1.7632e-10, -1.311e-11),
    14: (0.0, 1.1624e-04, -2.6691e-06, 7.0485e-09, 4.7389e-10, -1.2123e-11),
    18: (0.0, 1.7182e-04, 6.4707e-06, -7.02e-08, 4.1778e-09, 0.0),
    19: (0.0, 2.5249e-04, -8.8999e-06, -1.6699e-07, 8.0079e-09, 0.0),
    20: (0.0, 3.0911e-04, -1.2276e-05, -1.9881e-08, 4.6193e-09, 0.0),
    21: (0.0, 3.0206e-05, 9.8351e-08, 2.0669e-09, -2.6629e-11, 0.0),
    22: (0.0, 3.0043e-05, -1.5829e-07, 5.3849e-09, -3.42e-11, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d18, d20):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.721, 1.4, (1.84666, 23.78)),  # 1
        (39.622, 4.9, (1.603, 65.44)),
        (193.303, 0.1, None),
        (43.537, 3.2, (1.59282, 68.63)),
        (104.731, d5, None),  # 5
        (44.895, 1.2, (1.883, 40.76)),
        (9.906, 4.677, None),
        (-18.462, 1.1, (1.72903, 54.04)),
        (35.951, 0.1, None),
        (28.542, 1.8, (1.94595, 17.98)),  # 10
        (-346.262, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.112, 4.696, (1.58313, 59.38)),
        (-23.98, 0.1, None),
        (48.514, 2.926, (1.497, 81.61)),  # 15
        (-11.614, 0.7, (1.90366, 31.32)),
        (13.996, 2.0, (1.81474, 37.03)),
        (-34.396, d18, None),
        (-72.173, 0.8, (1.53071, 55.69)),
        (13.592, d20, None),  # 20
        (-94.682, 4.8, (1.53071, 55.69)),
        (-19.005, 16.911, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
