"""US9983391B2/example-3: zoom lens, 19 elements, 10.297 to 145.42 mm, f/4.12 to 5.78. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d24, d27, d31, d33
    1: (10.29728, 4.12, 39.65984, 2.1, 25.44232, 6.54666, 2.13021, 1.11813, 14.051031),
    2: (17.98475, 4.88, None, 11.36023, 18.07043, 6.31441, 2.36246, 8.99915, 14.051553),
    3: (34.94711, 5.49, None, 22.73111, 10.58381, 4.45845, 4.21842, 15.47141, 14.051566),
    4: (79.45072, 5.77, None, 34.07789, 3.75584, 3.0, 5.67687, 21.61332, 14.034617),
    5: (145.41967, 5.78, None, 40.86134, 1.5, 6.6325, 2.04437, 26.93973, 14.052745),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (10.0, 1.46758e-05, -1.20928e-07, 3.63942e-10, 2.23207e-12, -4.3833e-14),
    25: (0.0, -2.6876e-05, 3.45468e-09, -1.34363e-09, 2.46674e-11, 0.0),
    28: (0.0, 6.88321e-05, -1.3638e-07, 1.9101e-09, -1.82027e-10, 0.0),
    33: (0.0, 6.40427e-05, -1.2976e-07, -9.25012e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d12, d24, d27, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (147.9013, 1.635, (1.90265, 35.72)),  # 1
        (35.6621, 9.2469, (1.49782, 82.57)),
        (-200.0, 0.1, None),
        (39.16, 5.4354, (1.755, 52.33)),
        (1276.0689, d5, None),  # 5
        (500.0, 1.0, (1.85135, 40.1)),
        (9.9096, 4.0795, None),
        (-21.5362, 1.0, (1.883, 40.66)),
        (61.9357, 0.5771, None),
        (28.176, 3.3431, (1.80809, 22.74)),  # 10
        (-16.0125, 1.0, (1.883, 40.66)),
        (-68.1696, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (19.4128, 1.0, (2.001, 29.13)),
        (13.4853, 2.3758, (1.51823, 58.82)),  # 15
        (-100.7156, 0.1463, None),
        (15.0209, 4.0207, (1.51823, 58.82)),
        (204.4633, 1.8, None),
        (-28.332, 1.8512, (1.95, 29.37)),
        (-12.0, 1.0, (1.71999, 50.27)),  # 20
        (39.0032, 1.9232, None),
        (61.4199, 2.621, (1.59319, 67.9)),
        (-10.6309, 1.0, (2.00069, 25.46)),
        (-19.4068, d24, None),
        (16.3114, 1.0, (1.83441, 37.28)),  # 25
        (11.0229, 3.3231, (1.48749, 70.32)),
        (-43.6056, d27, None),
        (-14.4352, 1.0, (1.8208, 42.71)),
        (40.8079, 0.8343, None),
        (49.8401, 2.1154, (1.6727, 32.18)),  # 30
        (-34.3561, d31, None),
        (-30.0441, 1.094, (1.58313, 59.46)),
        (-18.4435, d33, None),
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
