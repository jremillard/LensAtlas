"""US8908284B2/embodiment-3: zoom lens, 18 elements, 18.6 to 193.23 mm, f/3.55 to 6.6. RayOptics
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
STOP = 19

POSITIONS = {  # focal length, F-number, half field, d5, d14, d16, d18, d24, d27, d33, d37
    1: (18.6, 3.55, 36.29, 1.2, 25.55, 4.42, 5.39, 5.55, 5.42, 17.27, 0.495533),
    2: (60.12, 5.59, 12.8, 28.26, 9.14, 6.21, 3.59, 6.69, 4.28, 39.53, 0.503216),
    3: (193.23, 6.6, 4.04, 59.61, 0.7, 8.49, 1.31, 8.07, 2.9, 49.52, 0.50303),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 4.0117e-08, 3.71896e-08, -3.23706e-10, 3.72882e-12),
    20: (0.0, -2.49915e-05, 9.28698e-09, -5.98683e-11, 0.0),
    32: (0.0, -9.78807e-06, 6.81962e-08, -6.75998e-10, 5.63904e-12),
}  # fmt: skip


def rows(d5, d14, d16, d18, d24, d27, d33, d37):
    """Surfaces 1 to 37: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (97.715, 2.0, (2.00069, 25.5)),  # 1
        (66.894, 6.47, (1.55332, 71.7)),
        (1868.666, 0.15, None),
        (55.219, 5.23, (1.497, 81.5)),
        (168.762, d5, None),  # 5
        (110.207, 1.2, (1.83481, 42.7)),
        (16.2, 0.15, (1.5164, 52.2)),
        (16.748, 6.13, None),
        (-28.249, 0.9, (1.804, 46.6)),
        (-321.109, 0.15, None),  # 10
        (61.575, 2.71, (1.95906, 17.5)),
        (-57.032, 0.28, None),
        (-46.554, 0.85, (1.883, 40.8)),
        (586.779, d14, None),
        (32.797, 1.82, (1.83481, 42.7)),  # 15
        (-174.519, d16, None),
        (-30.455, 0.8, (1.8, 29.8)),
        (86.564, d18, None),
        (0.0, 1.2, None),  # 19: stop
        (22.181, 3.79, (1.58313, 59.4)),  # 20
        (-48.174, 0.56, None),
        (29.122, 0.9, (1.84666, 23.8)),
        (16.099, 4.22, (1.48749, 70.2)),
        (-76.048, d24, None),
        (170.102, 0.7, (1.91082, 35.3)),  # 25
        (12.475, 2.72, (1.84666, 23.8)),
        (32.932, d27, None),
        (33.868, 1.68, (1.60562, 43.7)),
        (138.42, 0.1, None),
        (25.041, 2.31, (1.58144, 40.8)),  # 30
        (149.368, 2.24, None),
        (-23.824, 1.2, (1.85135, 40.1)),
        (-106.85, d33, None),
        (0.0, 1.21, (1.51633, 64.1)),
        (0.0, 1.1, None),  # 35
        (0.0, 0.5, (1.51633, 64.1)),
        (0.0, d37, None),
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
