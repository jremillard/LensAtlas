"""US8625204B2/example-6: zoom lens, 6 elements, 4.42 to 29.5 mm, f/3.22 to 7.29. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d2, d6, d12, d14
    1: (4.42, 3.22, 37.03, 0.6, 18.9, 2.83, 4.51),
    2: (8.82, 4.31, 23.72, 4.2, 8.35, 2.83, 8.29),
    3: (29.5, 7.29, 7.48, 23.01, 1.2, 6.35, 17.96),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (25254.8, -1.2659e-04, 0.0, 0.0),
    4: (-0.641412, 6.67205e-05, 8.38319e-06, -2.12522e-07),
    5: (1.59032, -7.16273e-04, 0.0, 0.0),
    6: (-2.17489, -6.21677e-04, 4.26433e-06, 3.17809e-08),
    8: (-0.626431, 5.61436e-04, 4.66623e-05, 1.40195e-06),
    9: (-17.6634, 7.84352e-04, 0.0, 0.0),
    10: (-1.40066, -7.19348e-04, 0.0, 0.0),
    11: (-1.82931, 1.85429e-03, 1.18881e-04, 1.4933e-05),
}  # fmt: skip


def rows(d2, d6, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (45.655, 1.4, (1.48749, 70.2)),  # 1
        (-145.547, d2, None),
        (1126.705, 0.7, (1.76802, 49.2)),
        (4.678, 2.3, None),
        (9.872, 1.5, (2.00178, 19.3)),  # 5
        (15.269, d6, None),
        (0.0, -0.5, None),  # 7: stop
        (4.34, 1.8, (1.55332, 71.7)),
        (-23.688, 1.0, None),
        (9.308, 0.5, (2.00178, 19.3)),  # 10
        (4.843, 0.6, None),
        (0.0, d12, None),
        (89.566, 0.6, (1.84666, 23.9)),
        (-27.475, d14, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 15
        (0.0, 2.34, None),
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
