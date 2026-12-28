"""US9995918B2/data-3: zoom lens, 12 elements, 56.8 to 241.19 mm, f/4.16 to 5.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d9, d15, d17, d21, d23
    1: (56.8, 4.16, 13.52, 7.03, 25.04, 10.67, 7.66, 15.54, 38.0),
    2: (137.0, 5.07, 5.69, 47.81, 12.66, 5.53, 6.15, 17.05, 55.53),
    3: (241.19, 5.88, 3.24, 62.03, 1.5, 2.74, 6.51, 16.69, 69.48),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -3.57241e-07, -1.28579e-09, -4.62925e-13, 2.10167e-15, -8.40703e-19),
    4: (0.0, 1.35466e-06, -3.99618e-10, -3.00824e-13, -8.25139e-17, 5.22754e-18),
    10: (0.0, -3.70891e-07, -3.86537e-09, 2.49758e-12, -5.53705e-14, -8.52614e-16),
    11: (0.0, -2.01512e-06, -2.13755e-09, -1.78457e-11, -1.4581e-13, 2.56989e-16),
    16: (0.0, -5.99353e-06, 1.55071e-08, 1.14805e-10, -2.53371e-13, 1.86211e-14),
    17: (0.0, 6.58617e-06, 2.82848e-08, -2.14273e-10, 3.26866e-12, 5.59603e-15),
}  # fmt: skip


def rows(d4, d9, d15, d17, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (42.265, 8.2, (1.60311, 60.6)),  # 1
        (-487.386, 0.2, None),
        (121.567, 3.0, (1.58306, 30.2)),
        (39.929, d4, None),
        (228.854, 1.0, (1.92411, 30.7)),  # 5
        (15.662, 3.35, (1.94719, 18.9)),
        (43.921, 2.01, None),
        (-40.012, 0.8, (1.73584, 53.7)),
        (635.989, d9, None),
        (165.474, 2.63, (1.58306, 30.2)),  # 10
        (-55.96, 4.12, None),
        (28.337, 5.6, (1.497, 81.5)),
        (-33.888, 2.0, (2.00069, 25.5)),
        (262.367, 4.23, None),
        (0.0, d15, None),  # 15: stop
        (42.636, 4.31, (1.58313, 59.4)),
        (-38.499, d17, None),
        (-45.076, 1.34, (1.834, 37.2)),
        (-33.037, 2.31, None),
        (-38.593, 1.0, (1.497, 81.5)),  # 20
        (27.172, d21, None),
        (61.152, 2.18, (1.834, 37.2)),
        (89.037, d23, None),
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
