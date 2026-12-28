"""US9581794B2/table-21: zoom lens, 10 elements, 5.5 to 63.26 mm, f/2.89 to 5.35. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d18, d20, d22
    1: (5.5, 2.89, 40.35, 1.17, 21.36, 3.6, 4.75, 1.145325),
    2: (19.1, 4.6, 13.6, 11.19, 5.46, 6.98, 11.95, 1.148674),
    3: (63.26, 5.35, 4.14, 33.66, 0.55, 14.37, 9.84, 1.225333),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (0.0, -2.81871e-04, -5.11247e-06, 1.83318e-07),
    8: (0.0, -2.96462e-04, 1.19054e-06, 1.27619e-07),
    17: (0.0, 2.88811e-04, -2.01055e-05, 4.61166e-06),
    18: (0.0, 1.95044e-03, 1.39324e-05, 9.3221e-06),
    19: (0.0, -1.0879e-04, -1.71692e-06, 0.0),
    20: (0.0, -1.40369e-04, -3.21016e-06, 1.01744e-08),
}  # fmt: skip


def rows(d4, d10, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.688, 1.0, (1.95375, 32.32)),  # 1
        (19.39, 0.47, None),
        (19.724, 4.03, (1.58913, 61.25)),
        (-148.353, d4, None),
        (-149.119, 0.7, (1.83481, 42.72)),  # 5
        (7.632, 2.84, None),
        (-27.93, 0.75, (1.54358, 55.71)),
        (12.19, 0.1, None),
        (11.572, 2.44, (1.92119, 23.96)),
        (75.516, d10, None),  # 10
        (0.0, 0.6, None),  # 11: stop
        (7.804, 1.27, (1.6968, 55.46)),
        (24.96, 0.1, None),
        (6.724, 2.24, (1.59349, 67)),
        (42.148, 1.48, (1.90366, 31.32)),  # 15
        (4.596, 0.4, None),
        (4.848, 1.51, (1.54358, 55.71)),
        (15.247, d18, None),
        (19.176, 2.3, (1.54358, 55.71)),
        (76.335, d20, None),  # 20
        (0.0, 0.8, (1.5168, 64.2)),
        (0.0, d22, None),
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
