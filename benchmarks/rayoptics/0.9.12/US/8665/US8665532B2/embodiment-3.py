"""US8665532B2/embodiment-3: zoom lens, 11 elements, 5.181 to 38.939 mm, f/3.4 to 6.12. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d17, d19, d21
    1: (5.1815, 3.40302, 39.7253, 0.3, 14.4163, 5.5987, 1.9885, 0.596964),
    2: (14.2154, 4.33636, None, 7.2154, 4.2071, 6.7856, 5.7136, 0.562644),
    3: (38.9393, 6.12376, None, 14.5362, 0.6423, 16.3276, 2.7558, 0.482604),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    6: (0.0, 7.50057e-05, -2.66662e-05, 6.89778e-06, -6.99029e-07, 3.29899e-08, -5.88238e-10),
    12: (1.21628, -1.04113e-03, 4.61226e-05, 2.66828e-06, -7.06023e-06, 1.78318e-06, -1.28262e-07),
    13: (0.0, 9.97876e-04, 2.29302e-05, 5.89349e-05, -2.25235e-05, 4.06752e-06, -2.5106e-07),
    18: (0.0, -4.76344e-04, 4.20634e-05, -4.94466e-06, 3.54004e-07, -1.83982e-08, 3.51067e-10),
    19: (0.0, -2.96228e-04, -2.32396e-05, 2.63333e-06, -1.45674e-07, -1.35053e-09, 1.23193e-10),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.326, 0.5, (2.00272, 19.3)),  # 1
        (11.7308, 0.01, (1.56732, 42.8)),
        (11.7308, 3.2082, (1.72342, 38)),
        (158.2828, d4, None),
        (87.3688, 0.3, (1.8047, 41)),  # 5
        (5.587, 2.6716, None),
        (-26.1012, 0.4, (1.72916, 54.7)),
        (18.9914, 0.15, None),
        (10.7987, 1.0279, (2.00272, 19.3)),
        (33.4411, d10, None),  # 10
        (0.0, 0.625, None),  # 11: stop
        (5.5326, 1.8186, (1.51845, 70)),
        (-14.3449, 0.15, None),
        (5.141, 1.9932, (1.6727, 32.2)),
        (-21.1476, 0.01, (1.56732, 42.8)),  # 15
        (-21.1476, 0.3, (1.84666, 23.8)),
        (3.5378, d17, None),
        (10.6239, 1.9857, (1.52996, 55.8)),
        (-100.0, d19, None),
        (0.0, 0.78, (1.5168, 64.2)),  # 20
        (0.0, d21, None),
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
