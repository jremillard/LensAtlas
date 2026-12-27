"""US11668914B2/example-3: zoom lens, 27 elements, 72.45 to 193 mm, f/2.83 to 2.93. RayOptics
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
    1: (72.4497, 2.83239, 16.8306, 1.0, 47.7393, 1.0, 2.4, 20.1578, 9.2347, 1.094265),
    2: (120.0003, 2.89398, None, 24.4387, 22.3112, 2.9893, 5.2518, 20.0419, 6.4988, 1.059679),
    3: (193.0002, 2.92822, None, 44.9034, 1.0, 3.8358, 3.0651, 26.0482, 2.6792, 1.069032),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    30: (9.97221, -3.94139e-06, -6.42008e-09, 9.84655e-11, -2.27304e-13, -2.10054e-17, 2.3109e-18),
    31: (-5.11777, 9.64e-07, -3.12961e-09, 9.40918e-11, -1.49427e-13, -4.27405e-16, 3.25178e-18),
}  # fmt: skip


def rows(d6, d16, d18, d35, d39, d41, d47):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.2282, 2.4, (1.90366, 31.3)),  # 1
        (79.0397, 1.4, None),
        (80.37, 9.5, (1.497, 81.6)),
        (0.0, 0.2, None),
        (76.8358, 8.9, (1.437, 95.1)),  # 5
        (1898.6547, d6, None),
        (487.4325, 3.8, (1.60562, 43.7)),
        (-192.0274, 0.2, None),
        (856.4336, 1.5, (1.6968, 55.5)),
        (40.435, 9.625, None),  # 10
        (-84.6589, 1.5, (1.48749, 70.4)),
        (47.1828, 0.01, (1.56732, 42.8)),
        (47.1828, 6.2, (1.90366, 31.3)),
        (-305.2809, 3.4131, None),
        (-53.2587, 1.5, (1.60311, 60.7)),  # 15
        (319.5297, d16, None),
        (64.0495, 6.4, (1.8045, 39.6)),
        (-141.7141, d18, None),
        (60.124, 3.5, (1.497, 81.6)),
        (171.5708, 2.7, None),  # 20
        (0.0, 3.0, None),  # 21: stop
        (-173.7603, 3.79, (1.437, 95.1)),
        (-44.7702, 0.01, (1.56732, 42.8)),
        (-44.7702, 1.2, (1.84666, 23.8)),
        (50.1478, 2.4, None),  # 25
        (35.4374, 1.5, (1.84666, 23.8)),
        (27.2542, 0.01, (1.56732, 42.8)),
        (27.2542, 6.0, (1.497, 81.6)),
        (342.129, 0.3, None),
        (82.9525, 5.4, (1.58578, 59.5)),  # 30
        (-60.736, 3.0, None),
        (-43.7303, 1.4, (1.6935, 53.2)),
        (-320.3249, 0.01, (1.56732, 42.8)),
        (-320.3249, 3.7, (1.85883, 30)),
        (-43.1887, d35, None),  # 35
        (0.0, 3.3, (1.86966, 20)),
        (-46.4584, 0.01, (1.56732, 42.8)),
        (-46.4584, 0.7, (1.70154, 41.1)),
        (35.1327, d39, None),
        (491.7514, 4.2, (1.84666, 23.8)),  # 40
        (-61.6507, d41, None),
        (-46.9831, 1.4, (1.84666, 23.8)),
        (117.6471, 0.2, None),
        (49.6263, 5.0, (1.717, 47.9)),
        (464.3283, 31.0, None),  # 45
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
