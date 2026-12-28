"""US12572003B2/example-7: zoom lens, 25 elements, 11.5 to 300 mm, f/2.7 to 4.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d12, d20, d25, d28
    1: (11.5, 2.7, 25.56, 1.79, 54.14, 25.58, 8.53),
    2: (58.64, 2.7, 5.36, 55.13, 2.02, 25.44, 7.45),
    3: (300.0, 4.89, 1.05, 72.25, 11.37, 2.56, 3.87),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    13: (-1.83093, 9.28166e-06, 4.57095e-08, -1.46641e-09, 1.79202e-11, -1.15334e-13, 3.82298e-16, -5.14147e-19),
    27: (-1.6006, -2.41963e-06, 1.17337e-09, -6.94747e-12, 1.70256e-14, -1.33847e-17, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d20, d25, d28):
    """Surfaces 1 to 48: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-199.291, 1.5, (1.741, 52.6)),  # 1
        (92.793, 0.75, None),
        (93.134, 11.35, (1.43387, 95.1)),
        (-232.794, 0.2, None),
        (175.628, 6.59, (1.43387, 95.1)),  # 5
        (-352.777, 17.06, None),
        (157.316, 6.9, (1.43387, 95.1)),
        (-320.965, 0.23, None),
        (118.129, 6.64, (1.43387, 95.1)),
        (-936.511, 0.3, None),  # 10
        (85.254, 4.81, (1.43387, 95.1)),
        (177.732, d12, None),
        (-300.301, 0.6, (1.78, 40)),
        (17.248, 7.34, None),
        (-35.541, 4.17, (1.738, 32.3)),  # 15
        (-17.07, 0.8, (1.75106, 43.1)),
        (-211.013, 0.18, None),
        (57.943, 4.98, (1.738, 32.3)),
        (-39.226, 0.6, (1.75106, 43.1)),
        (-72.989, d20, None),  # 20
        (-353.75, 0.5, (1.5941, 60.5)),
        (17.521, 3.03, (1.74951, 35.3)),
        (81.16, 2.7, None),
        (-35.674, 0.5, (1.59522, 67.7)),
        (68.5, d25, None),  # 25
        (0.0, 0.5, None),  # 26: stop
        (36.914, 4.67, (1.59522, 67.7)),
        (-266.118, d28, None),
        (93.731, 3.66, (1.43875, 94.9)),
        (-61.404, 0.2, None),  # 30
        (84.302, 3.81, (1.43875, 94.9)),
        (-51.43, 1.3, (1.64, 60.1)),
        (496.25, 0.2, None),
        (48.219, 1.3, (1.64, 60.1)),
        (24.53, 33.97, None),  # 35
        (30.272, 5.01, (1.43875, 94.9)),
        (-46.24, 0.2, None),
        (40.551, 5.13, (1.43875, 94.9)),
        (-21.793, 1.0, (1.6516, 58.5)),
        (-33.506, 1.05, None),  # 40
        (-40.693, 0.6, (1.95375, 32.3)),
        (37.319, 3.29, None),
        (45.065, 2.91, (1.76182, 26.5)),
        (-59.647, 1.0, (1.883, 40.8)),
        (-672.675, 4.87, None),  # 45
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.1)),
        (0.0, 7.39, None),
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
