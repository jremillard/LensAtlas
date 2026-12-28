"""US9116335B2/example-3: zoom lens, 11 elements, 5.17 to 82.14 mm, f/3.2 to 5.83. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21
    1: (5.17, 3.2, 33.41, 0.43, 21.4, 6.76, 6.82),
    2: (27.9, 4.75, 7.91, 19.06, 3.2, 5.55, 16.57),
    3: (82.14, 5.83, 2.7, 29.02, 0.1, 23.99, 6.14),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    10: (-0.256117, -2.25456e-04, 1.0212e-05, -3.39102e-07, 1.24412e-08, -2.48564e-10),
    11: (-18.1471, 3.63649e-05, -9.77458e-06, 3.13539e-07, -6.9928e-09, -9.45264e-11),
    12: (0.53573, -1.09921e-03, -4.57317e-05, -1.37667e-06, 2.94977e-07, 1.41087e-08),
    13: (-10.665, 3.80632e-04, 2.45994e-04, 1.72528e-05, -1.26302e-06, 1.29932e-07),
    15: (4.49208, 1.87248e-03, 2.04984e-04, -1.59008e-05, -1.23179e-06, -7.04818e-08),
    16: (1.35013, 2.54657e-03, -1.68711e-04, -3.20779e-05, -4.08649e-06, -3.78599e-07),
}  # fmt: skip


def rows(d5, d11, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.548, 1.0, (1.85478, 24.8)),  # 1
        (31.684, 2.9, (1.497, 81.5)),
        (709.473, 0.2, None),
        (27.56, 2.0, (1.6968, 55.5)),
        (71.116, d5, None),  # 5
        (116.559, 0.65, (1.6968, 55.5)),
        (6.113, 3.9, None),
        (89.535, 0.5, (1.48749, 70.2)),
        (7.264, 0.2, None),
        (7.322, 2.0, (1.6355, 23.9)),  # 10
        (16.651, d11, None),
        (4.297, 1.5, (1.58313, 59.4)),
        (9.871, 0.58, None),
        (0.0, 0.0, None),  # 14: stop
        (21.242, 0.7, (1.60737, 27)),  # 15
        (4.309, 0.6, None),
        (5.268, 1.4, (1.51823, 58.9)),
        (65.131, d18, None),
        (34.862, 1.85, (1.7725, 49.6)),
        (439.314, 0.5, (1.80518, 25.4)),  # 20
        (-64.421, d21, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 0.79, None),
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
