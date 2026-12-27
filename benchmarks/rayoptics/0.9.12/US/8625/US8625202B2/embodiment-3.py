"""US8625202B2/embodiment-3: zoom lens, 12 elements, 17.505 to 49.241 mm, f/4.64 to 5.96. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d10, d16, d21
    1: (17.5046, 4.63913, 34.1342, 0.4, 16.4817, 6.3911, 16.36488),
    2: (29.357, 5.5368, None, 4.2933, 8.0591, 8.5932, 18.690831),
    3: (49.2408, 5.95737, None, 8.8469, 1.0, 13.426, 16.376465),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    4: (0.0, -2.03822e-06, -4.32333e-08, 3.36354e-10, -1.61645e-12),
    8: (-1.00138, -1.59898e-05, -6.99543e-07, 1.49743e-08, -1.49297e-10),
    12: (0.0, 1.10586e-04, 5.15005e-06, 1.47279e-07, 9.63835e-11),
    13: (0.0, 5.88832e-04, 1.68294e-05, -7.98898e-08, 3.71724e-08),
    20: (0.0, -1.47283e-05, 2.33757e-07, -3.27684e-09, 1.61999e-11),
}  # fmt: skip


def rows(d5, d10, d16, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (284.2335, 1.0, (1.84666, 23.8)),  # 1
        (58.6874, 4.2005, (1.54982, 64.7)),
        (-70.0334, 0.1, None),
        (21.5613, 4.0863, (1.49964, 69.1)),
        (-520.8444, d5, None),  # 5
        (-815.5962, 0.7, (1.72916, 54.7)),
        (13.1676, 4.176, None),
        (-15.0566, 0.7, (1.74993, 45.4)),
        (25.4995, 2.5232, (1.84666, 23.8)),
        (-36.1583, d10, None),  # 10
        (0.0, 0.5, None),  # 11: stop
        (8.1141, 4.4141, (1.67251, 51.9)),
        (2562.3994, 0.1, None),
        (30.5368, 0.7, (1.7424, 30.4)),
        (5.558, 1.5423, (1.72364, 54.9)),  # 15
        (10.0047, d16, None),
        (-21.3085, 0.8287, (1.72412, 36.9)),
        (-86.6201, 1.523, (1.48749, 70.4)),
        (-46.8788, 0.4406, None),
        (51.5549, 3.0226, (1.72293, 54.9)),  # 20
        (-33.1042, d21, None),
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
