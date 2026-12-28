"""US11294158B2/example-3: zoom lens, 26 elements, 81.027 to 244.702 mm, f/2.76 to 3.3. RayOptics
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
STOP = 29

POSITIONS = {  # focal length, F-number, half field, d15, d23, d28, d34
    1: (81.027, 2.76, 16.1, 2.041, 32.862, 25.563, 16.013),
    2: (244.702, 3.3, 5.3, 62.993, 0.994, 6.072, 6.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 4.3978809e-08, 4.9176282e-12, -4.2033477e-15, 2.4438428e-18, -5.3226393e-22),
    14: (0.0, -7.6450943e-08, -9.4030701e-12, -8.2856022e-16, -1.1581302e-19, -1.488692e-22),
}  # fmt: skip


def rows(d15, d23, d28, d34):
    """Surfaces 1 to 47: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (642.97278, 2.9, (1.48749, 70.24)),  # 1
        (93.11328, 1.1, None),
        (89.42162, 8.618, (1.84666, 23.88)),
        (212.86324, 7.091, None),
        (-371.53014, 2.5, (1.90265, 35.77)),  # 5
        (172.97633, 2.291, None),
        (187.10445, 11.13, (1.53775, 74.7)),
        (-182.41037, 0.12, None),
        (142.97249, 2.46, (1.80518, 25.46)),
        (108.1117, 21.798, None),  # 10
        (106.79782, 2.5, (1.84666, 23.8)),
        (75.61594, 13.388, (1.437, 95.1)),
        (-1018.59156, 0.12, None),
        (80.25963, 9.438, (1.53775, 74.7)),
        (402.48254, d15, None),  # 15
        (77.09641, 6.941, (1.738, 32.33)),
        (-107.5989, 0.91, (1.4139, 100.82)),
        (65.7372, 3.853, None),
        (-935.39394, 0.81, (1.804, 46.53)),
        (37.45461, 3.024, (1.80518, 25.46)),  # 20
        (59.64383, 6.305, None),
        (-51.07866, 1.0, (1.816, 46.62)),
        (192.32408, d23, None),
        (272.8566, 3.787, (1.8485, 43.79)),
        (-125.15392, 0.12, None),  # 25
        (420.8413, 4.795, (1.53775, 74.7)),
        (-81.43983, 1.31, (1.84661, 23.88)),
        (-283.65163, d28, None),
        (0.0, 1.241, None),  # 29: stop
        (133.96017, 3.627, (1.56883, 56.04)),  # 30
        (-327.96392, 0.12, None),
        (60.05688, 9.224, (1.53775, 74.7)),
        (-59.02377, 0.8, (1.90043, 37.37)),
        (117.14418, d34, None),
        (60.86232, 1.2, (1.59349, 67)),  # 35
        (47.48298, 7.375, (1.5927, 35.31)),
        (-124.74716, 1.556, None),
        (47.0249, 6.555, (1.53775, 74.7)),
        (-790.46716, 0.7, (1.8707, 40.73)),
        (37.10259, 4.744, None),  # 40
        (622.15676, 3.905, (1.5186, 69.89)),
        (-67.8044, 23.148, None),
        (-34.20544, 0.81, (1.55032, 75.5)),
        (198.50236, 3.013, (1.84661, 23.88)),
        (-125.87949, 2.0, None),  # 45
        (0.0, 2.62, (1.5168, 64.2)),
        (0.0, 38.561, None),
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
