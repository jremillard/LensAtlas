"""US11137583B2/example-4: zoom lens, 9 elements, 24.7 to 68 mm, f/3.65 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d15, d20
    1: (24.7, 3.65, 37.42, 54.99, 1.04, 9.8, 27.45),
    2: (42.24, 5.6, 26.43, 19.93, 3.67, 14.67, 31.48),
    3: (68.0, 5.8, 17.65, 1.68, 5.37, 17.11, 47.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -1.11604e-05, 3.92586e-08, -4.74596e-11, 2.79045e-14, -6.76729e-17),
    4: (0.0, -1.58549e-05, 4.02828e-08, -7.80026e-11, 7.50653e-14, -1.50788e-16),
    12: (0.0, 5.75528e-05, 3.40033e-08, -3.37062e-09, 6.91212e-11, -5.58378e-13),
    17: (0.0, -2.53825e-05, 1.89925e-07, -1.11554e-09, 6.95886e-12, -1.47603e-14),
    18: (0.0, -2.86938e-05, 1.42511e-07, -8.00607e-10, 4.50593e-12, -7.89411e-15),
}  # fmt: skip


def rows(d6, d12, d15, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (112.989, 1.76, (1.51633, 64.1)),  # 1
        (21.052, 16.19, None),
        (-183.246, 2.0, (1.52996, 55.8)),
        (82.014, 0.15, None),
        (63.524, 3.15, (1.92119, 24)),  # 5
        (132.98, d6, None),
        (0.0, 2.81, None),  # 7: stop
        (19.087, 2.44, (1.618, 63.4)),
        (44.966, 6.09, None),
        (14.328, 1.1, (1.90043, 37.4)),  # 10
        (9.867, 8.2, (1.4971, 81.6)),
        (193.67, d12, None),
        (89.175, 0.7, (1.67003, 47.2)),
        (18.211, 1.3, None),
        (0.0, d15, None),  # 15
        (0.0, 3.29, None),
        (-430.822, 3.0, (1.52996, 55.8)),
        (-154.517, 0.27, None),
        (-131.167, 3.97, (1.6968, 55.5)),
        (-60.117, d20, None),  # 20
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
