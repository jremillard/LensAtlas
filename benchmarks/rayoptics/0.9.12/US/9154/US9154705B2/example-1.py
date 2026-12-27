"""US9154705B2/example-1: zoom lens, 18 elements, 4.75 to 95.55 mm, f/3.47 to 5.79. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27, d31
    1: (4.75, 3.47, 41.59, 0.8, 42.08, 2.13, 1.7, 6.5),
    2: (35.09, 5.48, None, 39.89, 11.94, 17.02, 4.23, 3.75),
    3: (259.93, 6.62, None, 69.17, 2.0, 9.18, 20.93, 1.29),
    4: (12.88, 4.07, None, 20.68, 22.53, 7.49, 4.39, 5.45),
    5: (95.55, 5.79, None, 59.26, 7.93, 18.18, 7.96, 1.36),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, 2.29902e-05, -2.09575e-09, 0.0),
    10: (0.0, 7.66117e-06, 0.0, 0.0),
    16: (0.0, -1.2961e-04, -1.08073e-06, -2.00539e-08),
    17: (0.0, 5.27185e-05, -1.01086e-06, 0.0),
    27: (0.0, -5e-07, 0.0, 0.0),
    31: (0.0, 1.36005e-04, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d14, d23, d27, d31):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (126.709, 1.4, (1.83481, 42.73)),  # 1
        (47.985, 0.01, (1.56384, 60.67)),
        (47.985, 6.75, (1.497, 81.54)),
        (-275.785, 0.25, None),
        (45.125, 5.45, (1.497, 81.54)),  # 5
        (378.115, d6, None),
        (218.051, 0.8, (1.883, 40.76)),
        (9.76, 4.91, None),
        (-21.176, 0.9, (1.74156, 49.21)),
        (296.526, 0.15, None),  # 10
        (24.57, 2.86, (1.92286, 18.9)),
        (-79.93, 0.01, (1.56384, 60.67)),
        (-79.93, 0.75, (1.83481, 42.73)),
        (66.813, d14, None),
        (0.0, 0.3, None),  # 15: stop
        (9.354, 2.97, (1.58233, 59.3)),
        (-32.203, 0.7, None),
        (11.6, 2.28, (1.53996, 59.46)),
        (333.982, 0.01, (1.56384, 60.67)),
        (333.982, 0.5, (1.90366, 31.32)),  # 20
        (7.491, 1.52, None),
        (18.755, 1.65, (1.497, 81.54)),
        (-54.592, d23, None),
        (591.522, 1.4, (1.63493, 23.9)),
        (-34.512, 0.33, None),  # 25
        (-19.822, 0.85, (1.53071, 55.69)),
        (13.494, d27, None),
        (22.965, 0.8, (1.63493, 23.9)),
        (14.617, 0.2, None),
        (15.306, 2.8, (1.53071, 55.69)),  # 30
        (-15.539, d31, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.53, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 35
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
