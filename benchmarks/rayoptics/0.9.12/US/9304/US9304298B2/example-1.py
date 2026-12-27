"""US9304298B2/example-1: zoom lens, 10 elements, 3.91 to 18.8 mm, f/4.01 to 5.85. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d13, d18, d20
    1: (3.91, 4.01, 44.785, 0.5, 9.26, 5.76, 1.68, 1.44),
    2: (8.54, 5.09, None, 4.11, 5.65, 2.26, 3.14, 3.48),
    3: (18.8, 5.85, None, 8.76, 1.0, 0.9, 4.36, 3.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.33845e-04, -4.38033e-06, 1.74779e-07, -3.45325e-09),
    6: (0.0, 1.78647e-04, -3.90166e-06, 1.64975e-07, -3.15774e-09),
    7: (0.0, 9.30133e-04, -7.5514e-05, -8.82412e-07, 9.03479e-08),
    8: (0.0, -9.10768e-04, 5.68096e-05, -6.37103e-06, -5.42047e-07),
    11: (0.0, -2.15456e-03, 7.25939e-05, 9.43097e-06, -3.99105e-07),
    12: (0.0, -1.12076e-03, 7.36307e-06, 7.46212e-06, 0.0),
    14: (0.0, -5.52046e-04, -1.13281e-05, 0.0, 0.0),
    15: (0.0, 8.27756e-04, -1.59393e-05, 7.53204e-07, 0.0),
    18: (0.0, -1.13944e-03, 5.39936e-05, -1.12183e-05, 0.0),
    19: (0.0, -2.80342e-03, 2.05341e-04, 0.0, 0.0),
    20: (0.0, -2.22654e-03, 1.32701e-04, 0.0, 0.0),
    21: (0.0, -6.73442e-05, 0.0, 0.0, 0.0),
    22: (0.0, -1.11186e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d13, d18, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (5868.194, 0.5, (2.001, 29.13)),  # 1
        (9.944, 2.15, None),
        (0.0, 8.1, (1.92286, 20.88)),
        (0.0, 0.15, None),
        (11.221, 2.85, (1.61881, 63.85)),  # 5
        (-11.727, d6, None),
        (-29.21, 0.5, (1.7703, 47.4)),
        (4.583, 1.25, None),
        (-40.857, 0.6, (1.6968, 55.53)),
        (11.727, 0.2, None),  # 10
        (7.066, 1.38, (1.80486, 24.74)),
        (224.805, d12, None),
        (0.0, d13, None),  # 13: stop
        (5.477, 2.81, (1.61881, 63.85)),
        (-13.884, 1.98, None),  # 15
        (13.769, 0.4, (2.001, 29.13)),
        (3.058, 2.95, (1.5067, 70.48)),
        (-27.236, d18, None),
        (-19.053, 0.6, (1.53071, 55.69)),
        (5.481, d20, None),  # 20
        (12.24, 2.9, (1.53071, 55.69)),
        (-9.81, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 2.17, None),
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
