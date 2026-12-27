"""US8885265B2/embodiment-4: zoom lens, 6 elements, 5.209 to 19.202 mm, f/3.17 to 6.76. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d14
    1: (5.2093, 3.17326, 37.3248, 11.4897, 3.734, 2.9596, 0.423926),
    2: (10.0672, 4.44961, None, 4.3515, 8.4185, 2.7266, 0.400006),
    3: (19.2016, 6.76467, None, 0.5, 16.4571, 3.1365, 0.325031),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    3: (0.0, -3.89766e-04, 3.34058e-05, -1.39655e-05, 2.10384e-06, -1.78017e-07, 7.91973e-09, -1.39541e-10),
    4: (0.0, -7.3665e-04, -1.39273e-05, -1.44311e-06, 5.25714e-08, 8.19929e-10, 0.0, 0.0),
    9: (0.0, -3.91363e-03, 7.59386e-05, -1.61445e-04, 2.43895e-05, -2.65327e-07, 0.0, 0.0),
    11: (0.0, 1.92164e-04, -6.62355e-05, 9.2645e-06, -5.49878e-07, 1.06738e-08, 0.0, 0.0),
    12: (0.0, 6.70155e-04, -1.53888e-04, 1.74044e-05, -9.08975e-07, 1.66473e-08, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d12, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (44.3037, 0.3, (1.72916, 54.7)),  # 1
        (5.0082, 1.6397, None),
        (7.8293, 1.2535, (1.6355, 23.9)),
        (14.2139, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (4.4625, 1.6149, (1.72916, 54.7)),
        (-6.7055, 0.5912, (1.62004, 36.3)),
        (23.4556, 0.4172, None),
        (7.4705, 0.9925, (1.6355, 23.9)),
        (3.7475, d10, None),  # 10
        (53.1485, 1.5476, (1.5431, 56)),
        (-13.5121, d12, None),
        (0.0, 0.78, (1.5168, 64.2)),
        (0.0, d14, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
