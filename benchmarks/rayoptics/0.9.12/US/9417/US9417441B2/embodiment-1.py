"""US9417441B2/embodiment-1: zoom lens, 12 elements, 15.202 to 32.723 mm, f/2.05 to 2.76. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d12, d15, d20
    1: (15.2017, 2.0519, 27.9526, 23.8184, 10.923, 8.5716, 10.1789, 0.965),
    2: (20.2492, 2.25945, None, 11.2043, 14.3314, 12.273, 6.2787, 10.3695),
    3: (32.7226, 2.76113, None, 1.0, 1.0029, 18.5847, 3.4138, 30.4555),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    3: (-0.784882, -4.04914e-05, -2.71935e-08, 3.62767e-10, -1.17929e-12, 0.0, 0.0),
    4: (-0.604644, -8.22178e-05, -1.49789e-07, 6.60797e-10, -3.50928e-12, 0.0, 0.0),
    19: (0.0, -6.60041e-06, -9.70801e-08, 1.7177e-09, -1.34824e-11, -2.50893e-14, 5.04447e-16),
    20: (0.0, 4.79045e-06, -6.61736e-08, 5.64223e-10, 4.90637e-12, -1.44009e-13, 6.95154e-16),
}  # fmt: skip


def rows(d7, d9, d12, d15, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.6044, 1.2, (1.54814, 45.8)),  # 1
        (18.0988, 1.45, None),
        (14.0157, 2.6, (1.52996, 55.8)),
        (10.8903, 9.55, None),
        (-37.3282, 1.0, (1.48749, 70.4)),  # 5
        (37.3282, 4.1, (1.834, 37.3)),
        (-168.7132, d7, None),
        (75.2324, 2.7, (1.48749, 70.4)),
        (-75.2324, d9, None),
        (35.3446, 4.1, (1.72916, 54.7)),  # 10
        (-77.9765, 0.8, (1.64769, 33.8)),
        (1182.4032, d12, None),
        (0.0, 1.85, None),  # 13: stop
        (-41.1572, 0.6, (1.65412, 39.7)),
        (59.9721, d15, None),  # 15
        (-20.9504, 0.6, (1.72047, 34.7)),
        (43.8463, 4.8, (1.53775, 74.7)),
        (-24.7523, 0.15, None),
        (67.4436, 4.96, (1.4965, 81.5)),
        (-24.8632, d20, None),  # 20
        (34.0907, 5.85, (1.6779, 50.7)),
        (-535.962, 2.7181, None),
        (0.0, 14.0, (1.5168, 64.2)),
        (0.0, 0.65, (1.5168, 64.2)),
        (0.0, 11.3, None),  # 25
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
