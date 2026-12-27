"""US8665532B2/embodiment-6: zoom lens, 11 elements, 5.174 to 38.986 mm, f/3.33 to 6.13. RayOptics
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
    1: (5.1741, 3.33258, 39.6961, 0.3, 13.981, 5.5392, 2.5583, 0.590763),
    2: (14.2159, 4.48231, None, 7.1473, 4.6401, 8.3586, 5.2807, 0.572661),
    3: (38.9864, 6.12929, None, 14.5962, 0.4013, 17.0324, 3.465, 0.544231),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    5: (0.0, 1.77604e-04, -2.20211e-06, 3.36483e-09, 0.0, 0.0),
    6: (0.0, 1.31794e-04, -6.16913e-06, 2.36041e-06, -1.29947e-07, 2.81369e-09),
    12: (0.0, -4.54176e-04, -1.76469e-05, 4.29393e-06, -3.41897e-07, 0.0),
    13: (0.0, 4.45972e-04, -3.07567e-06, 1.99978e-06, -1.30307e-07, 0.0),
    18: (0.0, -2.37774e-04, 1.14625e-05, -6.99293e-07, 2.36503e-08, -1.02186e-09),
    19: (0.0, -1.20609e-04, -1.09827e-06, 3.03996e-07, -3.01827e-08, 0.0),
}  # fmt: skip


def rows(d4, d10, d17, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.8352, 0.5, (1.92286, 20.9)),  # 1
        (11.7716, 0.01, (1.56732, 42.8)),
        (11.7716, 3.2132, (1.70154, 41.1)),
        (199.6983, d4, None),
        (199.4225, 0.3, (1.8047, 41)),  # 5
        (5.5661, 2.8128, None),
        (-13.7153, 0.4, (1.7725, 49.6)),
        (316.8819, 0.15, None),
        (15.1361, 0.9545, (1.94595, 18)),
        (157.5211, d10, None),  # 10
        (0.0, 0.625, None),  # 11: stop
        (5.8979, 2.4382, (1.5441, 56.1)),
        (-12.1047, 0.15, None),
        (5.1434, 1.653, (1.6968, 55.5)),
        (-16.9717, 0.01, (1.56732, 42.8)),  # 15
        (-16.9717, 0.3, (1.90366, 31.3)),
        (3.7779, d17, None),
        (8.4524, 1.6188, (1.51443, 63.3)),
        (27.615, d19, None),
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
