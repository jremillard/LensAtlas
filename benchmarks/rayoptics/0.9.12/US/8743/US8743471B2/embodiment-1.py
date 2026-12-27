"""US8743471B2/embodiment-1: zoom lens, 9 elements, 14.49 to 40.531 mm, f/3.64 to 5.82. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (14.4902, 3.64008, 40.7383, 17.0276, 2.0929, 6.4825, 14.198851),
    2: (24.2337, 5.30432, None, 6.6607, 6.564, 7.2449, 14.198662),
    3: (40.5305, 5.82465, None, 0.6, 13.4281, 9.2689, 14.197471),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (0.0, -2.93817e-05, -3.76091e-07, 0.0, 0.0),
    3: (0.0, 1.02745e-04, -2.96307e-06, 7.20352e-08, -6.88162e-10),
    4: (0.0, 8.27369e-05, -2.9246e-06, 6.16726e-08, -6.12881e-10),
    7: (0.0, -4.56841e-05, 7.79393e-08, -5.36872e-09, -1.13968e-09),
    8: (0.0, 4.14571e-05, -3.06241e-08, -1.38984e-08, -1.02011e-09),
    15: (0.0, 1e-04, -1.1379e-05, 3.01367e-07, -3.11212e-09),
    16: (0.0, 1.20867e-04, -1.18142e-05, 2.1782e-07, -1.42329e-09),
    17: (0.0, 7.69393e-05, -9.88168e-07, 1.17069e-08, -8.74673e-11),
    18: (0.0, 5.55736e-05, -1.09755e-06, 1.39235e-08, -9.84665e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (16.4038, 0.8, (1.854, 40.4)),  # 1
        (8.7051, 5.367, None),
        (-16.234, 0.5, (1.587, 59.6)),
        (-1000.0, 0.2, None),
        (22.1001, 1.2267, (1.94595, 18)),  # 5
        (40.7038, d6, None),
        (11.894, 2.0186, (1.772, 50)),
        (-1000.0, 1.0, None),
        (0.0, 2.0, None),  # 9: stop
        (25.2782, 0.6036, (1.90366, 31.3)),  # 10
        (7.3355, 2.7496, (1.497, 81.6)),
        (-33.3068, 1.5, None),
        (33.7086, 1.2, (1.58144, 40.9)),
        (-92.6243, d14, None),
        (89.0187, 0.4, (1.772, 50)),  # 15
        (10.65, d16, None),
        (43.1348, 3.2014, (1.772, 50)),
        (-62.4231, d18, None),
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
