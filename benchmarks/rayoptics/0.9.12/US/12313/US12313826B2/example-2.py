"""US12313826B2/example-2: zoom lens, 16 elements, 10.31 to 19.394 mm, f/4.62 to 5.83. RayOptics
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
STOP = 17

POSITIONS = {  # focal length, F-number, half field, d10, d20, d24, d29
    1: (10.31, 4.625, 55.344, 25.062, 1.457, 5.723, 38.108103),
    2: (14.992, 5.233, None, 8.757, 2.644, 4.536, 45.676731),
    3: (19.394, 5.828, None, 0.77, 3.179, 4.001, 53.471325),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-0.961, -1.1e-05, -2.98e-08, 1.59e-10, 2.68e-13),
    4: (-0.792, -3.6e-06, 8.87e-08, 2.1e-10, -2.3e-13),
    26: (0.0, 5.66e-05, 5.08e-08, -2.05e-09, 3.5e-11),
}  # fmt: skip


def rows(d10, d20, d24, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.2152, 2.4, (1.7725, 49.62)),  # 1
        (18.0784, 0.2, (1.56093, 36.64)),
        (12.8098, 13.5, None),
        (38.7253, 0.2, (1.55389, 38.09)),
        (33.7793, 1.5, (1.8061, 40.97)),  # 5
        (15.4957, 6.413, None),
        (-222.7658, 1.3, (1.68348, 54.8)),
        (47.0349, 0.1, None),
        (25.7276, 4.15, (1.71736, 29.57)),
        (-234.9661, d10, None),  # 10
        (0.0, 1.1, None),
        (24.5947, 2.55, (1.72825, 28.38)),
        (-16.154, 0.8, (1.91082, 35.25)),
        (27.1775, 1.92, None),
        (-248.1745, 1.58, (1.5168, 63.88)),  # 15
        (-25.4538, 1.455, None),
        (0.0, 1.802, None),  # 17: stop
        (21.5078, 3.28, (1.53172, 48.78)),
        (-15.0998, 0.9, (1.91082, 35.25)),
        (-23.4243, d20, None),  # 20
        (-112.1885, 0.8, (1.91082, 35.25)),
        (28.2245, 0.697, None),
        (18.6097, 1.83, (1.5168, 63.88)),
        (78.161, d24, None),
        (-60.8267, 1.35, (1.5311, 55.91)),  # 25
        (-34.6017, 0.6, None),
        (-134.5982, 0.8, (1.91082, 35.25)),
        (21.0465, 5.6, (1.48749, 70.31)),
        (-15.2651, d29, None),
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
