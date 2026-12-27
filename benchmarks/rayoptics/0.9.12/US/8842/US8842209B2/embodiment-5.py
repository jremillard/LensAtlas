"""US8842209B2/embodiment-5: zoom lens, 13 elements, 13.502 to 81.001 mm, f/4.15 to 5.8. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d2, d9, d12, d19, d22, d24
    1: (13.5018, 4.15076, 39.3542, 2.7655, 25.9558, 19.6131, 1.6, 5.5374, 14.461631),
    2: (33.0689, 5.13167, None, 16.9948, 11.7282, 8.6892, 4.4082, 13.6514, 14.526957),
    3: (81.0015, 5.80068, None, 27.7019, 1.0, 0.7, 12.9018, 13.1681, 14.615769),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, 1.35387e-06, -2.77397e-09, 1.24762e-11, -2.11268e-14),
    3: (0.0, 3.09025e-05, -2.03946e-07, 1.22351e-09, -3.34324e-12),
    13: (0.0, -6.11018e-05, -4.84088e-08, -2.73108e-09, -1.00566e-11),
    14: (0.0, 5.0844e-06, 7.69362e-07, -9.13172e-09, 4.1851e-11),
    18: (0.0, -9.66849e-05, -3.46095e-08, 1.73619e-08, -1.01549e-10),
    19: (0.0, 1.60513e-06, -3.99441e-07, 1.86779e-08, -6.91678e-11),
    22: (0.0, 2.84621e-05, 5.43768e-07, -1.53477e-08, 1.63961e-10),
    23: (0.0, 9.62399e-06, -5.77267e-07, 9.07172e-09, -6.96748e-11),
    24: (0.0, -2.4388e-05, -8.03498e-07, 1.04752e-08, -6.92387e-11),
}  # fmt: skip


def rows(d2, d9, d12, d19, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.8762, 9.6328, (1.57773, 62.7)),  # 1
        (-661.4561, d2, None),
        (-156.9496, 0.1, (1.51358, 51.6)),
        (794.2956, 1.0, (1.91082, 35.2)),
        (13.8679, 6.1499, None),  # 5
        (-25.2362, 0.6, (1.883, 40.8)),
        (209.4078, 0.2, None),
        (65.4404, 2.2827, (1.95906, 17.5)),
        (-55.4272, d9, None),
        (0.0, 1.0, None),  # 10: stop
        (54.9737, 1.0096, (1.92647, 27.3)),
        (140.2144, d12, None),
        (11.5095, 5.1646, (1.51845, 70)),
        (-29.6638, 0.2, None),
        (53.5578, 2.5706, (1.5168, 64.2)),  # 15
        (-35.5058, 0.55, (2.001, 29.1)),
        (14.4184, 1.3, None),
        (17.2119, 5.7047, (1.58913, 61.3)),
        (-20.9047, d19, None),
        (-479.4141, 4.6608, (1.92286, 20.9)),  # 20
        (-10.4785, 0.8, (1.88202, 37.2)),
        (14.8542, d22, None),
        (33.4997, 4.0023, (1.51845, 70)),
        (-168.1708, d24, None),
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
