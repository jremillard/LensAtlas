"""US9274324B2/embodiment-1: zoom lens, 11 elements, 4.87 to 18.505 mm, f/1.44 to 2.5. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d2, d8, d18, d20, d22
    1: (4.8701, 1.4419, 42.7088, 0.5, 27.7559, 2.2969, 1.5, 2.632537),
    2: (9.4812, 1.83212, None, 8.9454, 10.3818, 7.0241, 2.1043, 2.643011),
    3: (18.5051, 2.50051, None, 18.2293, 1.0006, 15.9677, 2.3765, 2.631652),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.60161e-05, 1.35741e-07, -1.01182e-09, 2.89791e-12),
    4: (0.0, -5.90365e-05, -4.14701e-07, 4.2854e-09, -7.68639e-11),
    9: (0.0926923, -1.7014e-05, 9.77899e-07, -2.27301e-08, 6.05659e-10),
    10: (0.0, 7.12689e-05, 1.10909e-06, -1.92216e-08, 7.96891e-10),
    18: (0.0, 3.55157e-05, 7.63891e-07, -3.54067e-08, 8.48322e-10),
    20: (0.0, -1.05553e-04, 7.26019e-06, -2.35521e-07, 3.25007e-09),
    21: (0.0, -3.32833e-04, 1.87418e-05, -5.98809e-07, 9.07556e-09),
}  # fmt: skip


def rows(d2, d8, d18, d20, d22):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.201, 3.142, (1.48749, 70.4)),  # 1
        (-228.852, d2, None),
        (237.631, 0.75, (1.88202, 37.2)),
        (10.924, 5.586, None),
        (-24.527, 0.951, (1.48842, 81.7)),  # 5
        (35.11, 1.4, None),
        (33.216, 2.5, (2.00272, 19.3)),
        (930.312, d8, None),
        (12.554, 3.5, (1.86836, 41.6)),
        (247.24, 1.272, None),  # 10
        (11.292, 2.058, (1.72769, 53.6)),
        (271.358, 0.5, (1.8156, 22.6)),
        (7.591, 2.679, None),
        (0.0, 2.221, None),  # 14: stop
        (351.358, 1.0, (1.66688, 29.7)),  # 15
        (17.59, 0.75, None),
        (15.111, 2.5, (1.725, 54)),
        (-38.415, d18, None),
        (11.34, 3.0, (1.69548, 55.9)),
        (30.138, d20, None),  # 20
        (15.886, 0.75, (1.88938, 37.9)),
        (13.587, d22, None),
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
