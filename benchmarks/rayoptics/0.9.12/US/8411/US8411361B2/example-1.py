"""US8411361B2/example-1: zoom lens, 13 elements, 5.17 to 17.25 mm, f/3.79 to 4.98. RayOptics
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
    1: (5.17, 3.79, 40.035, 0.8, 7.5424, 7.9283, 4.1114, 0.600458),
    2: (11.0537, 4.2, 19.82, 5.5036, 2.8387, 3.6819, 8.3578, 0.601969),
    3: (17.25, 4.98, 12.865, 7.1424, 1.2, 1.0248, 11.0146, 0.606643),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (1.1186, -1.225e-04, 2.48e-06, -1.0975e-07, -2.2767e-09),
    8: (-7.6722, -1.7284e-04, 3.8696e-06, -1.1935e-07, 2.2733e-09),
    10: (-8.587, 4.1078e-03, -2.6754e-04, 1.2906e-05, -1.1196e-07),
    15: (-9.926, 1.9632e-03, -8.5037e-05, 5.8409e-06, -2.3851e-07),
    20: (-3.4156, -9.4016e-05, 1.0613e-05, -7.4403e-07, 2.1518e-08),
}  # fmt: skip


def rows(d8, d13, d19, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (53.1535, 0.85, (1.84666, 23.78)),  # 1
        (9.0578, 1.14, None),
        (13.4761, 1.81, (1.497, 81.54)),
        (28.2319, 0.83, None),
        (0.0, 8.2, (1.83481, 42.71)),  # 5
        (0.0, 0.2, None),
        (17.0331, 2.4, (1.76802, 49.24)),
        (-18.1329, d8, None),
        (-252.7177, 0.8, (1.83441, 37.28)),
        (6.1877, 1.17, None),  # 10
        (-9.5427, 0.8, (1.755, 52.32)),
        (10.0818, 1.32, (1.92286, 18.9)),
        (-96.4453, d13, None),
        (0.0, 0.2, None),  # 14: stop
        (8.6457, 1.45, (1.7433, 49.32)),  # 15
        (-21.2915, 0.2, None),
        (6.7323, 1.82, (1.58313, 59.37)),
        (-6.1296, 0.8, (1.883, 40.76)),
        (6.7554, d19, None),
        (12.9217, 3.0, (1.59201, 67.02)),  # 20
        (-5.7, 0.8, (1.84666, 23.78)),
        (-9.4333, d22, None),
        (23.5838, 2.23, (1.48749, 70.23)),
        (-6.7713, 1.2, (1.90366, 31.31)),
        (-177.2712, 0.6, None),  # 25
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
