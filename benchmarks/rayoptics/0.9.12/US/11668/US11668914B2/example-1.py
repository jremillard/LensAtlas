"""US11668914B2/example-1: zoom lens, 27 elements, 72.45 to 193.291 mm, f/2.86 to 2.93. RayOptics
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
STOP = 21

POSITIONS = {  # focal length, F-number, half field, d6, d16, d18, d35, d39, d41, d47
    1: (72.4503, 2.85653, 16.853, 1.0, 44.0729, 1.0, 2.4, 22.5695, 7.9035, 1.105433),
    2: (120.0005, 2.91267, None, 21.9842, 20.6237, 3.465, 5.5734, 21.2927, 6.0068, 1.089611),
    3: (193.2912, 2.92713, None, 40.3077, 1.0, 4.7651, 3.444, 26.0456, 3.3833, 1.059866),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (10.0141, -3.83964e-06, -9.27978e-09, 9.80778e-11, -3.00132e-13, 3.69143e-16, 8.53756e-19),
    31: (-1.56601, 2.33763e-06, -4.63015e-09, 5.44291e-11, 9.02742e-15, -6.659e-16, 2.2792e-18),
}  # fmt: skip


def rows(d6, d16, d18, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (113.8864, 2.4, (1.90366, 31.3)),  # 1
        (73.343, 1.4, None),
        (73.2697, 10.9387, (1.437, 95.1)),
        (-1099.6098, 0.2, None),
        (73.0121, 9.0624, (1.437, 95.1)),  # 5
        (1427.7847, d6, None),
        (325.2386, 3.8173, (1.7552, 27.5)),
        (-237.6458, 0.2, None),
        (1883.8525, 1.5, (1.70154, 41.1)),
        (36.6259, 9.3504, None),  # 10
        (-106.8087, 1.5, (1.497, 81.6)),
        (41.5501, 0.01, (1.56732, 42.8)),
        (41.5501, 6.1903, (1.90366, 31.3)),
        (-2919.0945, 4.3472, None),
        (-47.2941, 1.5, (1.62299, 58.1)),  # 15
        (1090.4665, d16, None),
        (72.8984, 6.2043, (1.834, 37.3)),
        (-125.9193, d18, None),
        (54.1597, 3.5, (1.497, 81.6)),
        (129.1863, 2.7, None),  # 20
        (0.0, 3.0, None),  # 21: stop
        (-306.6843, 4.4656, (1.437, 95.1)),
        (-41.6596, 0.01, (1.56732, 42.8)),
        (-41.6596, 1.2, (1.84666, 23.8)),
        (50.7424, 2.4, None),  # 25
        (38.5161, 1.5, (1.84666, 23.8)),
        (29.5561, 0.01, (1.56732, 42.8)),
        (29.5561, 6.0, (1.497, 81.6)),
        (446.8342, 0.3, None),
        (85.8436, 5.4, (1.58699, 59.5)),  # 30
        (-66.5674, 3.0, None),
        (-55.0039, 1.4, (1.58144, 40.9)),
        (-317.6263, 0.01, (1.56732, 42.8)),
        (-317.6263, 3.7, (1.84666, 23.8)),
        (-47.9926, d35, None),  # 35
        (-3242.457, 3.3034, (1.86966, 20)),
        (-45.6851, 0.01, (1.56732, 42.8)),
        (-45.6851, 0.7, (1.70154, 41.1)),
        (37.6684, d39, None),
        (328.8951, 4.2171, (1.72825, 28.3)),  # 40
        (-62.1032, d41, None),
        (-44.1059, 1.4, (1.84666, 23.8)),
        (238.3554, 0.2, None),
        (47.9979, 4.8174, (1.65844, 50.9)),
        (198.7161, 31.0, None),  # 45
        (0.0, 2.1, (1.5168, 64.2)),
        (0.0, d47, None),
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
