"""US9235037B2/example-1: zoom lens, 8 elements, 12.24 to 41.18 mm, f/3.63 to 5.74. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (12.24, 3.631, 45.6, 21.61, 2.077, 6.431),
    2: (22.45, 4.559, 26.05, 8.889, 6.221, 10.331),
    3: (41.18, 5.743, 14.85, 1.55, 13.4, 15.168),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 6.3095e-05, -5.163e-06, 8.5489e-08, -5.2838e-10, 8.2e-13),
    4: (0.0, -8.5006e-05, 2.3032e-06, -8.0995e-08, 5.8944e-10, 9.6444e-13),
    5: (0.0, -1.655e-04, 5.3129e-06, -6.3757e-08, 5.8933e-11, 1.7278e-13),
    6: (0.0, -8.5352e-05, -1.2738e-06, 1.0586e-07, -1.6152e-09, 5.4327e-12),
    8: (0.0, -5.4003e-05, -1.116e-06, 4.8916e-08, -1.2686e-09, 0.0),
    9: (0.0, 8.5204e-05, -7.2046e-07, 2.3364e-08, -9.2428e-10, 0.0),
    12: (0.0, -3.9591e-05, 3.1189e-07, -8.0865e-09, -2.2218e-10, 0.0),
    13: (0.0, 1.4055e-03, -6.9765e-05, 2.0005e-06, -2.4498e-08, 0.0),
    14: (0.0, 1.512e-03, -6.6186e-05, 1.7698e-06, -2.0638e-08, 0.0),
    15: (0.0, -1.0033e-05, 1.0004e-06, -3.4917e-09, -3.8383e-11, 2.4084e-13),
    16: (0.0, 9.4025e-06, -1.9232e-07, 1.6315e-08, -1.7709e-10, 6.0101e-13),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.952, 0.8, (1.83481, 42.71)),  # 1
        (10.155, 4.717, None),
        (-70.369, 0.7, (1.53071, 55.69)),
        (17.346, 0.2, None),
        (16.108, 2.28, (1.63493, 23.9)),  # 5
        (94.815, d6, None),
        (0.0, 0.0, None),  # 7: stop
        (11.597, 2.704, (1.72903, 54.04)),
        (-48.854, 2.371, None),
        (37.526, 0.4, (1.91082, 35.25)),  # 10
        (7.5, 3.8, (1.497, 81.54)),
        (-17.919, d12, None),
        (-28.586, 0.655, (1.53071, 55.69)),
        (15.539, d14, None),
        (482.827, 4.441, (1.53071, 55.69)),  # 15
        (-19.757, 14.397, None),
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
