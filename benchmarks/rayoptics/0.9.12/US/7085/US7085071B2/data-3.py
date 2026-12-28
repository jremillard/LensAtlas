"""US7085071B2/data-3: zoom lens, 8 elements, 5.001 to 14.6 mm, f/2.82 to 4.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d4, d8, d9, d14, d16
    1: (5.00129, 2.8183, 32.6, 1.1003, 9.19626, 6.36534, 3.52296, 1.30081),
    2: (8.6997, 3.491, 18.8, 5.56209, 4.72989, 3.83244, 6.08876, 1.26767),
    3: (14.5996, 4.4109, 11.6, 8.99644, 1.30016, 1.00059, 8.82056, 1.368),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 4.548e-04, -2.7092e-06, 1.5948e-08),
    3: (0.0, -2.9898e-04, -9.7346e-07, -1.6495e-09),
    5: (0.0, 3.7614e-06, 6.5555e-06, -1.9164e-07),
    6: (0.0, -5.1829e-04, 1.0921e-05, -1.6448e-06),
    10: (0.0, -1.4632e-04, -7.8272e-06, -4.4522e-07),
    11: (0.0, 3.0501e-04, -5.0277e-06, -7.2756e-07),
}  # fmt: skip


def rows(d4, d8, d9, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-11.3542, 12.5, (1.58423, 30.49)),  # 1
        (0.0, 0.15, None),
        (9.0445, 2.8, (1.58313, 59.38)),
        (-382.1602, d4, None),
        (-27.3827, 0.9, (1.8061, 40.92)),  # 5
        (5.1693, 0.7, None),
        (7.1225, 1.8, (1.84666, 23.78)),
        (30.6902, d8, None),
        (0.0, d9, None),  # 9: stop
        (7.138, 2.5, (1.7432, 49.34)),  # 10
        (-27.5424, 0.15, None),
        (7.2126, 1.9993, (1.58913, 61.14)),
        (-100.0, 0.7, (1.84666, 23.78)),
        (3.9513, d14, None),
        (7.7782, 2.0, (1.618, 63.33)),  # 15
        (-381.4171, d16, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 1.0, None),  # 20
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
