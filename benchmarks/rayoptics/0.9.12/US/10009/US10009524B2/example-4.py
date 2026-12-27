"""US10009524B2/example-4: zoom lens, 13 elements, 11.45 to 33.532 mm, f/1.86 to 2.95. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d2, d4, d13, d19, d21, d23, d25
    1: (11.4502, 1.86315, 41.4658, 0.5, 16.8567, 10.3, 1.5, 2.0, 15.2257, 0.49997),
    2: (19.6005, 2.50039, None, 6.0744, 7.9462, 5.724, 2.4819, 13.0676, 14.8426, 0.499303),
    3: (33.5325, 2.94774, None, 14.3152, 4.0, 1.1, 3.2711, 28.5509, 14.0111, 0.496368),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 1.06332e-05, -7.56712e-08, 4.96782e-10, -2.45315e-12, 3.64417e-15),
    4: (0.0, -3.06297e-05, -2.72106e-07, 1.39527e-09, -1.27916e-11, 0.0),
    5: (0.0, -1.2112e-05, 1.92951e-07, 4.52482e-09, -7.79497e-11, 0.0),
    10: (0.0, 3.4111e-05, 2.25464e-07, -5.90529e-10, -2.18961e-12, 0.0),
    16: (0.0, -4.2897e-05, -7.83963e-08, -4.77595e-10, 2.82882e-13, 0.0),
    22: (0.0, 7.10643e-06, -1.08788e-07, 5.62687e-10, -3.42233e-13, 0.0),
    23: (0.0, 3.61473e-05, -2.57333e-07, 1.56356e-09, -2.6681e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d13, d19, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (115.7766, 3.1051, (1.48708, 70.4)),  # 1
        (-76.1177, d2, None),
        (-66.8665, 1.15, (1.71621, 55.1)),
        (16.4285, d4, None),
        (-11.8943, 0.9, (1.69692, 32.2)),  # 5
        (17.6999, 0.01, (1.56732, 42.8)),
        (17.6999, 1.7623, (1.84503, 43.1)),
        (51.1304, 0.01, None),
        (41.6873, 1.6296, (1.99871, 25.4)),
        (-81.9972, 0.3793, None),  # 10
        (0.0, 0.3, None),  # 11: stop
        (73.8762, 1.9397, (1.8467, 23.8)),
        (-42.9306, d13, None),
        (19.1068, 3.8251, (1.497, 81.6)),
        (-32.9874, 0.2, None),  # 15
        (37.7362, 2.9331, (1.7292, 54.7)),
        (-21.2888, 0.01, (1.56732, 42.8)),
        (-21.2888, 0.35, (1.66637, 31.4)),
        (-250.9679, d19, None),
        (278.7113, 0.35, (1.80903, 25.8)),  # 20
        (15.0563, d21, None),
        (21.1076, 7.0, (1.51845, 70)),
        (-79.4283, d23, None),
        (0.0, 0.4, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
