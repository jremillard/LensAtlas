"""US8724231B2/example-1: zoom lens, 12 elements, 5.18 to 66.05 mm, f/3.07 to 6.42. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24, d26
    1: (5.18, 3.07, 33.59, 0.5, 18.28, 1.36, 4.68, 8.1, 2.3756),
    2: (22.0, 4.67, 8.89, 11.14, 6.91, 12.73, 5.05, 7.72, 2.393108),
    3: (66.05, 6.42, 2.98, 16.87, 4.3, 15.29, 10.75, 1.97, 2.418019),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (-0.26626, 1.25506e-04, -1.40891e-05, 1.00423e-06, -2.39914e-08),
    13: (-0.23375, -3.57071e-05, -1.50723e-06, 1.80588e-08, 0.0),
    14: (0.0, 4.19704e-05, 0.0, 0.0, 0.0),
    23: (0.0, -2.08667e-04, 1.3819e-06, -2.20568e-08, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (36.28, 1.1, (1.84666, 23.8)),  # 1
        (22.075, 5.0, (1.497, 81.5)),
        (3819.484, 0.1, None),
        (21.953, 3.4, (1.713, 53.9)),
        (83.784, d5, None),  # 5
        (67.363, 1.05, (1.84954, 40.1)),
        (7.239, 2.86, None),
        (-11.608, 0.6, (1.883, 40.8)),
        (8.601, 0.19, None),
        (9.629, 2.04, (1.94595, 18)),  # 10
        (-92.242, 4.8, None),
        (0.0, d12, None),
        (8.197, 2.52, (1.55332, 71.7)),
        (-83.098, 1.0, None),
        (0.0, 1.0, None),  # 15: stop
        (9.731, 0.6, (1.84666, 23.8)),
        (6.137, 1.4, None),
        (10.932, 3.42, (1.54814, 45.8)),
        (-10.241, 0.6, (1.8061, 33.3)),
        (-44.165, d20, None),  # 20
        (-16.021, 0.7, (1.7725, 49.6)),
        (232.382, d22, None),
        (14.352, 3.61, (1.48749, 70.2)),
        (-13.063, d24, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 25
        (0.0, d26, None),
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
