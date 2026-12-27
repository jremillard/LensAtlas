"""US8587876B2/example-8: zoom lens, 7 elements, 4.93 to 18.55 mm, f/3.5 to 6.99. RayOptics 0.9.12.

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
    1: (4.93, 3.5, 44.375, 11.82, 1.61, 3.03),
    2: (10.45, 5.95, None, 4.17, 13.08, 1.65),
    3: (18.55, 6.99, None, 0.4, 24.07, 0.42),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.07313e-03, -3.15508e-05, 3.1668e-07),
    2: (3.578, 8.36072e-04, 2.19679e-05, -8.04809e-07),
    5: (0.0, -8.89903e-04, 2.56386e-05, 0.0),
    6: (0.0, -7.55491e-04, 1.73458e-05, 0.0),
    8: (0.0, -5.31694e-04, -5.99689e-07, 0.0),
    9: (0.0, 4.86196e-04, 0.0, 0.0),
    14: (0.0, 4.43386e-04, -2.67304e-06, 0.0),
    15: (0.0, -3.08363e-04, 4.65425e-06, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-7.831, 0.95, (1.5311, 55.91)),  # 1
        (12.001, 1.92, None),
        (0.0, 7.0, (1.883, 40.8)),
        (0.0, 0.3, None),
        (-287.847, 1.51, (1.63493, 23.9)),  # 5
        (-23.89, d6, None),
        (0.0, 0.7, None),  # 7: stop
        (6.094, 2.45, (1.58313, 59.46)),
        (-13.769, 0.1, None),
        (18.727, 3.22, (1.72, 46.02)),  # 10
        (-11.693, 0.52, (1.8, 29.84)),
        (4.561, d12, None),
        (13.324, 3.33, (1.51633, 64.06)),
        (-10.02, d14, None),
        (-12.56, 0.6, (1.5311, 55.91)),  # 15
        (-12.973, 0.35, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
