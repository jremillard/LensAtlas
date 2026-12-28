"""US8767313B2/embodiment-4: zoom lens, 27 elements, 34 to 255 mm, f/2.7. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 34

POSITIONS = {  # focal length, F-number, half field, d20, d26, d30, d33
    1: (34.0, 2.7, 24.58, 0.46, 19.41, 83.16, 2.0),
    2: (102.2, 2.7, 8.65, 65.27, 7.72, 21.94, 10.09),
    3: (255.0, 2.7, 3.49, 97.03, 1.99, 4.17, 1.83),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    21: (21.592, -7.46493e-07, -3.81583e-07, -1.14152e-08, -9.77038e-11, 2.66135e-11, -1.57108e-12, -4.88691e-15, 9.73495e-16, 1.72228e-17, -9.77886e-19),
    30: (-21212.7, -1.03485e-06, -1.66067e-07, -2.96554e-08, 9.63198e-10, 1.12857e-11, 1.15647e-12, -1.56984e-13, 1.54902e-15, 1.32849e-16, -2.67831e-18),
}  # fmt: skip


def rows(d20, d26, d30, d33):
    """Surfaces 1 to 53: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-1768.653, 4.0, (1.72916, 54.7)),  # 1
        (200.355, 1.0, None),
        (197.192, 9.91, (1.84666, 23.8)),
        (438.805, 8.71, None),
        (-782.602, 4.0, (1.6968, 55.5)),  # 5
        (476.091, 3.24, None),
        (927.727, 13.43, (1.62041, 60.3)),
        (-272.528, 0.18, None),
        (297.793, 3.5, (1.80518, 25.4)),
        (127.627, 0.2, None),  # 10
        (128.536, 17.16, (1.497, 81.5)),
        (-7347.511, 26.37, None),
        (183.761, 8.18, (1.43387, 95.1)),
        (562.632, 3.27, None),
        (-2281.275, 3.3, (1.72047, 34.7)),  # 15
        (967.845, 0.2, None),
        (182.53, 9.96, (1.59522, 67.7)),
        (5067.572, 0.2, None),
        (173.197, 8.83, (1.59522, 67.7)),
        (901.442, d20, None),  # 20
        (165.452, 2.0, (1.7725, 49.6)),
        (37.484, 14.04, None),
        (-75.989, 1.78, (1.5924, 68.3)),
        (108.454, 0.2, None),
        (73.81, 8.74, (1.7552, 27.5)),  # 25
        (-276.608, d26, None),
        (-279.465, 4.93, (1.738, 32.3)),
        (-79.517, 1.62, None),
        (-56.412, 1.78, (1.7725, 49.6)),
        (-2642.236, d30, None),  # 30
        (-66.467, 1.78, (1.804, 46.6)),
        (187.556, 4.41, (1.92286, 18.9)),
        (-782.376, d33, None),
        (0.0, 2.22, None),  # 34: stop
        (602.289, 5.57, (1.62041, 60.3)),  # 35
        (-82.45, 0.22, None),
        (272.024, 7.14, (1.62041, 60.3)),
        (-126.138, 0.22, None),
        (116.914, 8.84, (1.43875, 94.9)),
        (-75.619, 2.22, (1.84666, 23.8)),  # 40
        (-440.27, 0.22, None),
        (41.28, 7.66, (1.5924, 68.3)),
        (208.257, 32.07, None),
        (-125.932, 1.33, (2.0033, 28.3)),
        (30.988, 2.38, None),  # 45
        (59.354, 5.67, (1.92286, 18.9)),
        (758.351, 13.92, None),
        (-24.749, 2.77, (1.883, 40.8)),
        (-33.641, 0.22, None),
        (238.064, 6.79, (1.5924, 68.3)),  # 50
        (-60.008, 4.01, None),
        (100.755, 7.62, (1.48749, 70.2)),
        (-96.66, 48.98, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
