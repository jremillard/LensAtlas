"""US9904042B2/embodiment-2: zoom lens, 13 elements, 3.71 to 207.667 mm, f/2.9 to 6.1. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d21, d23, d25, d27, d29
    1: (3.7099, 2.90017, 47.5874, 0.5, 38.0, 1.7974, 2.0026, 2.0, 4.9383, 0.872461),
    2: (27.7639, 5.35598, None, 38.0, 9.5098, 14.6317, 8.0931, 5.0, 1.3142, 0.874691),
    3: (207.667, 6.09833, None, 65.6266, 1.5, 23.2941, 2.9963, 16.9543, 1.0, 0.8319),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, 1.43019e-04, 2.7447e-06, -7.80981e-08, 5.36677e-10),
    10: (0.0, 1.29417e-04, 7.19533e-07, -5.80983e-08, 4.77012e-10),
    16: (0.0, -1.56386e-04, -7.8842e-07, 1.88743e-09, -2.53388e-10),
    26: (0.0, -4.14955e-04, 1.61134e-05, -2.07107e-07, 4.36533e-09),
    27: (0.0, -1.54889e-04, 1.99095e-05, -1.0251e-07, -6.16053e-10),
}  # fmt: skip


def rows(d6, d12, d21, d23, d25, d27, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (104.4508, 1.35, (1.8061, 33.3)),  # 1
        (50.9058, 0.01, (1.56732, 42.8)),
        (50.9058, 4.8262, (1.497, 81.6)),
        (-543.0874, 0.2, None),
        (46.8261, 3.4608, (1.59282, 68.6)),  # 5
        (152.6114, d6, None),
        (133.5365, 0.7, (1.8042, 46.5)),
        (8.4934, 5.8115, None),
        (-13.8364, 0.7, (1.772, 50)),
        (63.8311, 0.4206, None),  # 10
        (29.3574, 1.9542, (1.94595, 18)),
        (-70.1578, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (11.4905, 2.1537, (1.62041, 60.3)),
        (100.0, 4.0384, None),  # 15
        (15.4689, 3.4435, (1.55332, 71.7)),
        (-11.0751, 0.01, (1.56732, 42.8)),
        (-11.0751, 0.5, (1.8061, 33.3)),
        (17.0228, 0.9652, None),
        (361.7592, 1.7625, (1.5441, 56.1)),  # 20
        (-14.3037, d21, None),
        (17.3151, 1.1123, (1.5441, 56.1)),
        (82.7879, d23, None),
        (-27.7067, 0.5, (1.497, 81.6)),
        (12.2595, d25, None),  # 25
        (26.3322, 2.56, (1.5441, 56.1)),
        (-10.8175, d27, None),
        (0.0, 0.78, (1.5168, 64.2)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
