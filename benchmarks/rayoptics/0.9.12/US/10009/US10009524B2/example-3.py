"""US10009524B2/example-3: zoom lens, 14 elements, 11.45 to 33.529 mm, f/1.87 to 2.91. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d4, d15, d21, d23, d25
    1: (11.45, 1.87208, 40.8312, 0.5, 13.8774, 9.4502, 2.0, 14.5524, 1.308912),
    2: (19.5998, 2.33515, None, 6.7751, 7.8119, 4.9582, 13.7003, 13.9033, 1.309167),
    3: (33.5295, 2.91235, None, 13.1973, 4.1906, 0.8817, 28.156, 12.1663, 1.299082),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 2.66603e-05, -1.65542e-07, 1.1005e-09, -4.98313e-12, 8.99032e-15),
    4: (0.0, -1.36753e-05, -3.04909e-07, 2.27029e-09, -1.78104e-11, 0.0),
    9: (0.0, -1.2891e-04, -7.98357e-07, 2.61864e-08, -7.66611e-10, 0.0),
    10: (0.0, 1.67441e-05, 9.35569e-07, 1.00703e-08, -4.30087e-10, 0.0),
    12: (0.0, 1.6578e-04, 1.37167e-06, 1.70598e-09, -1.58908e-10, 0.0),
    18: (0.0, -5.25692e-05, -2.58344e-08, -1.60196e-09, 7.45356e-12, 0.0),
    22: (0.0, 1.37651e-06, -6.68856e-08, 6.666e-10, -6.25777e-13, 0.0),
    23: (0.0, 2.65331e-05, -2.03694e-07, 1.99956e-09, -4.46837e-12, 0.0),
}  # fmt: skip


def rows(d2, d4, d15, d21, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.7647, 4.3182, (1.48016, 59.6)),  # 1
        (-282.856, d2, None),
        (-98.3227, 1.15, (1.85, 47)),
        (15.1018, d4, None),
        (-87.7008, 0.9, (1.90723, 20.9)),  # 5
        (39.504, 0.01, (1.56732, 42.8)),
        (39.504, 1.2407, (1.85, 47)),
        (-65.93, 1.2489, None),
        (-25.4435, 0.5, (1.877, 26.8)),
        (-44.052, 1.3665, None),  # 10
        (0.0, 1.0434, None),  # 11: stop
        (-15.4805, 0.6, (1.43, 95)),
        (43.5266, 0.01, (1.59732, 42.8)),
        (43.5266, 2.3399, (1.98879, 20.6)),
        (-28.1664, d15, None),  # 15
        (18.2053, 3.872, (1.497, 81.6)),
        (-32.0784, 0.15, None),
        (50.1021, 3.0348, (1.85, 47)),
        (-18.7938, 0.01, (1.56732, 42.8)),
        (-18.7938, 0.7, (1.6508, 22.9)),  # 20
        (14.2753, d21, None),
        (19.4859, 5.9156, (1.51845, 70)),
        (273.979, d23, None),
        (0.0, 0.9, (1.5168, 64.2)),
        (0.0, d25, None),  # 25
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
