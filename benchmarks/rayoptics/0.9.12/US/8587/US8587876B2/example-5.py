"""US8587876B2/example-5: zoom lens, 7 elements, 5.08 to 24.89 mm, f/3.53 to 7.12. RayOptics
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
    1: (5.08, 3.53, 39.715, 11.29, 0.88, 4.11),
    2: (10.7, 6.52, None, 6.49, 15.36, 1.66),
    3: (24.89, 7.12, None, 0.17, 33.63, 0.18),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, -2.63657e-04, 1.77497e-05, -1.81542e-07),
    2: (-1.425, -6.38603e-04, 2.69705e-05, 1.09615e-07),
    5: (0.0, -4.8645e-05, 1.37828e-05, 2.19119e-07),
    6: (0.0, -1.25722e-05, 1.01429e-05, 4.24691e-07),
    8: (0.0, -1.98072e-04, -9.73181e-07, 0.0),
    9: (0.0, 3.50148e-04, 0.0, 0.0),
    14: (0.0, 6.32017e-04, -1.49821e-06, 0.0),
    15: (0.0, -7.22139e-04, 2.07229e-05, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-18.216, 1.07, (1.73077, 40.51)),  # 1
        (8.915, 1.79, None),
        (0.0, 7.0, (1.883, 40.8)),
        (0.0, 0.3, None),
        (28.919, 1.76, (1.92286, 20.88)),  # 5
        (-513.186, d6, None),
        (0.0, 0.7, None),  # 7: stop
        (6.418, 2.35, (1.4971, 81.56)),
        (-40.841, 0.11, None),
        (6.321, 3.06, (1.55332, 71.68)),  # 10
        (16.806, 0.4, (1.8, 29.84)),
        (3.917, d12, None),
        (12.842, 2.84, (1.4971, 81.56)),
        (-9.729, d14, None),
        (-20.0, 0.61, (1.5311, 55.91)),  # 15
        (-20.0, 0.35, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.2, None),  # 20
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
