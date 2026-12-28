"""US8411361B2/example-3: zoom lens, 13 elements, 5.17 to 18.2 mm, f/3.63 to 5.04. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d19, d22, d29
    1: (5.17, 3.63, 39.88, 0.8, 6.5431, 0.2872, 7.0787, 4.6779, 0.602555),
    2: (12.5387, 4.18, 17.725, 5.1318, 1.95, 0.5486, 3.0106, 8.7456, 0.604737),
    3: (18.2, 5.04, 12.32, 6.2305, 1.2, 0.1999, 1.0, 10.7556, 0.607278),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (3.5892, -2.4132e-04, -6.2762e-07, -5.2322e-10, -1.9329e-09),
    8: (-9.9672, -2.1107e-04, 5.7745e-06, -1.2164e-07, 9.9942e-10),
    10: (-7.3099, 5.0196e-03, -3.6752e-04, 2.0484e-05, -4.1136e-07),
    15: (0.0268, -2.9219e-04, -3.137e-06, -7.4243e-07, 1.1479e-07),
    20: (-10.0, 2.5999e-04, -5.9107e-06, -2.5634e-07, 1.0806e-08),
}  # fmt: skip


def rows(d8, d13, d14, d19, d22, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.4293, 0.8, (2.00069, 25.46)),  # 1
        (9.6002, 0.8, None),
        (12.2387, 2.07, (1.48749, 70.23)),
        (46.9835, 0.6, None),
        (0.0, 8.0, (2.00069, 25.46)),  # 5
        (0.0, 0.2, None),
        (14.7058, 2.31, (1.76802, 49.24)),
        (-17.3539, d8, None),
        (-43.1345, 0.8, (1.77377, 47.17)),
        (5.4668, 1.08, None),  # 10
        (-27.7417, 0.8, (1.804, 46.57)),
        (5.0, 1.1, (2.00069, 25.46)),
        (18.4084, d13, None),
        (0.0, d14, None),  # 14: stop
        (7.4404, 1.4, (1.58313, 59.46)),  # 15
        (-40.7751, 0.2, None),
        (6.5502, 1.43, (1.69895, 30.13)),
        (-12.1745, 0.8, (1.90366, 31.31)),
        (6.0889, d19, None),
        (12.0526, 3.0, (1.59201, 67.05)),  # 20
        (-5.7161, 0.8, (1.94594, 17.98)),
        (-8.4537, d22, None),
        (30.5102, 1.44, (1.497, 81.54)),
        (-7.667, 0.8, (1.883, 40.76)),
        (-597.2878, 2.43, None),  # 25
        (0.0, 0.65, (1.54437, 70.51)),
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
