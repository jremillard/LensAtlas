"""US9052496B2/example-3: zoom lens, 12 elements, 12.247 to 84.602 mm, f/3.97 to 6.14. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d19, d21
    1: (12.247, 3.971, 42.3, 0.5, 7.643, 5.0, 1.245, 3.136),
    2: (28.002, 5.535, None, 9.477, 5.36, 1.0, 4.254, 15.063),
    3: (84.602, 6.138, None, 33.036, 1.0, 1.0, 6.857, 20.653),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, -5.6373e-04, 1.7822e-05, -4.7379e-07, 6.0826e-09, 0.0),
    9: (0.0, -5.5856e-04, 1.9459e-05, -5.2477e-07, 7.0911e-09, 0.0),
    13: (0.0, -8.1e-05, 5.2425e-07, -3.7122e-08, 4.5e-10, -1.597e-12),
    14: (0.0, -9.429e-05, 2.3854e-06, -6.4913e-08, 4.7975e-10, 2.47e-12),
    18: (0.0, -2.1094e-04, 9.5687e-06, -2.3448e-07, 0.0, 0.0),
    19: (0.0, 1.6006e-04, 1.1727e-05, -1.4875e-07, 0.0, 0.0),
    20: (0.0, -8.8376e-05, -2.736e-06, -2.1134e-08, 2.5e-09, 0.0),
    21: (0.0, -5.5452e-05, -4.5732e-06, 2.0582e-08, 1.2856e-09, 0.0),
    22: (0.0, -2.3579e-05, 4.9528e-07, -1.6664e-09, 4.736e-13, 0.0),
    23: (0.0, -9.3071e-06, 2.3579e-07, 1.2742e-09, -7.4127e-12, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d19, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.045, 1.4, (2.00069, 25.46)),  # 1
        (37.338, 5.1, (1.497, 81.61)),
        (266.383, 0.1, None),
        (36.947, 4.0, (1.497, 81.61)),
        (113.697, d5, None),  # 5
        (46.864, 1.2, (1.883, 40.76)),
        (8.223, 5.087, None),
        (-17.424, 1.1, (1.72903, 54.04)),
        (40.986, 0.1, None),
        (45.911, 2.0, (1.94595, 17.98)),  # 10
        (-57.159, d11, None),
        (0.0, d12, None),  # 12: stop
        (9.566, 4.957, (1.497, 81.54)),
        (-44.397, 0.173, None),
        (13.646, 3.918, (1.497, 81.61)),  # 15
        (-15.752, 0.8, (1.90366, 31.32)),
        (-87.539, 0.1, None),
        (113.088, 1.7, (1.76802, 49.24)),
        (73.379, d19, None),
        (88.795, 0.8, (1.83441, 37.28)),  # 20
        (15.658, d21, None),
        (-256.424, 5.276, (1.4971, 81.56)),
        (-18.331, 14.737, None),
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
