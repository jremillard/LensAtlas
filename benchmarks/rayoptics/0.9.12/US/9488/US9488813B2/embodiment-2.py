"""US9488813B2/embodiment-2: zoom lens, 20 elements, 1 to 2.716 mm, f/2.93 to 2.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d30, d32, d34, d36
    1: (1.0005, 2.92639, 16.984, 0.0164, 0.1379, 0.1301, 0.0651, 0.0938, 0.2219, 0.0194, 0.262199),
    2: (1.6484, 2.91752, 10.304, 0.5176, 0.0567, 0.1044, 0.0862, 0.0282, 0.0981, 0.0987, 0.458151),
    3: (2.7162, 2.91484, 6.2342, 1.0623, 0.0284, 0.0139, 0.154, 0.0688, 0.0209, 0.1757, 0.469076),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -1.32554e+00, 1.31306e+00, -7.00923e+01, 8.82313e+02, -4.58927e+03),
}  # fmt: skip


def rows(d5, d13, d21, d23, d30, d32, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.9358, 0.0335, (1.90366, 31.3)),  # 1
        (1.2916, 0.1059, (1.497, 81.6)),
        (23.2158, 0.0014, None),
        (1.445, 0.0965, (1.497, 81.6)),
        (50.8405, d5, None),  # 5
        (-59.0865, 0.0167, (1.63854, 55.4)),
        (0.6447, 0.0689, None),
        (-0.6808, 0.0167, (1.63854, 55.4)),
        (0.8245, 0.0416, (1.92286, 20.9)),
        (4.3493, 0.0268, None),  # 10
        (0.0, 0.0209, None),  # 11: stop
        (0.9105, 0.0291, (1.92286, 20.9)),
        (1.6305, d13, None),
        (3.8566, 0.0524, (1.80139, 45.4)),
        (-0.897, 0.0167, (1.92286, 20.9)),  # 15
        (-2.8665, 0.0042, None),
        (0.8911, 0.0932, (1.59282, 68.6)),
        (-0.8308, 0.0044, None),
        (1.0293, 0.085, (1.497, 81.6)),
        (-0.6731, 0.0167, (1.92286, 20.9)),  # 20
        (-2.0718, d21, None),
        (7.1398, 0.0153, (1.62041, 60.3)),
        (0.5202, d23, None),
        (10.4392, 0.0746, (1.92286, 20.9)),
        (-0.4357, 0.0153, (1.72825, 28.3)),  # 25
        (0.8287, 0.0349, None),
        (-2.5971, 0.0139, (1.90366, 31.3)),
        (1.7841, 0.0352, None),
        (-1.0261, 0.0293, (2.001, 29.1)),
        (-0.6535, d30, None),  # 30
        (0.887, 0.0906, (1.59349, 67)),
        (-0.6958, d32, None),
        (-0.6592, 0.0181, (1.83481, 42.7)),
        (1.2877, d34, None),
        (0.7849, 0.0872, (1.762, 40.1)),  # 35
        (13.8338, d36, None),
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
