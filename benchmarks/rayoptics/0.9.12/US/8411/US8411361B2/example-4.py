"""US8411361B2/example-4: zoom lens, 13 elements, 5.17 to 17.25 mm, f/3.79 to 4.98. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d19, d22, d29
    1: (5.17, 3.79, 40.02, 0.8, 7.5202, 7.9043, 4.117, 0.591731),
    2: (11.21, 4.2, 19.56, 5.5718, 2.7484, 3.6209, 8.4003, 0.591297),
    3: (17.2499, 4.98, 12.865, 7.1202, 1.2, 1.0205, 11.0004, 0.587302),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.926, -1.2657e-04, 1.0474e-06, -4.4623e-08, 1.0028e-09),
    8: (-8.8335, -1.72e-04, 2.7826e-06, -6.0027e-08, 1.0538e-09),
    10: (-9.4402, 4.9173e-03, -3.8781e-04, 2.498e-05, -6.0664e-07),
    15: (-9.3597, 1.7672e-03, -6.498e-05, 4e-06, -1.5423e-07),
    20: (-3.322, -1.0102e-04, 9.0886e-06, -6.0404e-07, 1.6984e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.5588, 0.85, (1.84666, 23.78)),  # 1
        (9.141, 0.93, None),
        (12.0609, 1.87, (1.48749, 70.23)),
        (22.6706, 1.0, None),
        (0.0, 7.8, (1.834, 37.16)),  # 5
        (0.0, 0.2, None),
        (15.908, 2.43, (1.76802, 49.24)),
        (-19.2882, d8, None),
        (1405.3136, 0.8, (1.83441, 37.28)),
        (6.0514, 1.2, None),  # 10
        (-9.3219, 0.8, (1.755, 52.32)),
        (9.8308, 1.32, (1.92286, 18.9)),
        (-110.1293, d13, None),
        (0.0, 0.2, None),  # 14: stop
        (8.7802, 1.45, (1.7433, 49.32)),  # 15
        (-20.2367, 0.2, None),
        (6.9464, 1.81, (1.58313, 59.37)),
        (-6.0891, 0.8, (1.883, 40.76)),
        (7.0138, d19, None),
        (12.845, 3.0, (1.59201, 67.02)),  # 20
        (-5.7031, 0.8, (1.84666, 23.78)),
        (-9.3039, d22, None),
        (27.6756, 2.21, (1.48749, 70.23)),
        (-6.4806, 1.2, (1.90366, 31.31)),
        (-100.2856, 0.6, None),  # 25
        (0.0, 0.6, (1.54437, 70.51)),
        (0.0, 1.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, d29, None),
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
