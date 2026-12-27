"""US8988783B2/example-5: zoom lens, 14 elements, 12.25 to 39.1 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d10, d18, d21
    1: (12.25, 2.88, 44.46, 0.8433, 19.7674, 1.8876, 4.6989),
    2: (21.92, 2.88, None, 3.1723, 6.3586, 8.2567, 9.7482),
    3: (39.1, 2.88, None, 26.5044, 1.0555, 13.0735, 11.7552),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (-9.0073, 1.7086e-05, 7.3258e-08, -5.0052e-10, 1.3518e-12),
    5: (0.2022, -2.0814e-05, -1.0324e-07, 2.0273e-09, -2.2396e-11),
    12: (-2.136, 7.7286e-07, -5.8809e-08, -8.1816e-10, -3.2776e-12),
    13: (8.4339, 4.0121e-05, -3.1751e-08, -1.2712e-09, -5.4995e-13),
    18: (-0.7208, 5.6768e-07, 1.3061e-08, 1.1822e-11, -1.162e-14),
    19: (9.0337, -1.7254e-06, -4.0437e-08, 3.1029e-09, -3.4898e-11),
}  # fmt: skip


def rows(d3, d10, d18, d21):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.0572, 2.4, (1.92286, 18.9)),  # 1
        (44.2744, 7.101, (1.6968, 55.53)),
        (207.849, d3, None),
        (159.5696, 1.5, (1.7432, 49.29)),
        (12.8384, 7.332, None),  # 5
        (-22.1355, 1.2, (1.497, 81.54)),
        (22.1355, 4.241, (1.7552, 27.51)),
        (-56.895, 1.807, None),
        (-16.7113, 1.1, (1.7725, 49.6)),
        (-29.9316, d10, None),  # 10
        (0.0, 1.0, None),  # 11: stop
        (29.3834, 4.596, (1.58313, 59.38)),
        (-148.0986, 3.53, None),
        (91.1635, 4.632, (1.497, 81.54)),
        (-24.2108, 0.13, None),  # 15
        (42.3361, 1.2, (1.80518, 25.42)),
        (15.6885, 8.296, (1.497, 81.54)),
        (-32.0641, d18, None),
        (573.6706, 0.92, (1.8061, 40.88)),
        (12.8813, 2.041, (1.94595, 17.98)),  # 20
        (17.2342, d21, None),
        (30.0105, 1.395, (2.00069, 25.46)),
        (22.6466, 7.173, (1.58313, 59.38)),
        (-36.2011, 12.5585, None),
        (0.0, 4.0, (1.51633, 64.14)),  # 25
        (0.0, 0.8, None),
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
