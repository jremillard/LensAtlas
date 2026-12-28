"""US8203799B2/example-12: zoom lens, 13 elements, 5.168 to 24.98 mm, f/3.85 to 4.9. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d7, d14, d20, d22
    1: (5.16807, 3.8491, 40.2, 0.50976, 14.50965, 3.55819, 2.47317),
    2: (11.09828, 4.8811, 18.8, 4.26794, 7.81403, 3.08303, 6.16095),
    3: (24.97964, 4.9, 8.7, 9.52443, 1.00035, 0.76752, 9.7578),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (2.856, 1.8714e-04, 0.0, 0.0),
    2: (-38.3865, 2.0376e-04, 0.0, 0.0),
    5: (0.0, -3.1212e-04, 1.1835e-06, -1.7089e-09),
    6: (0.0148, 1.2707e-04, -4.9915e-08, -8.325e-08),
    7: (0.0, 3.7661e-05, 9.8786e-08, -1.8127e-09),
    10: (0.0, -1.2807e-03, -1.7246e-05, 3.7853e-07),
    11: (0.0, -3.3865e-04, 0.0, 0.0),
    12: (0.0, -1.1217e-03, 7.2681e-07, 5.7064e-07),
    16: (0.2986, -1.97e-04, 1.1517e-05, -1.4583e-06),
    17: (0.7439, 6.6763e-04, -3.9796e-06, 0.0),
    25: (-0.3518, 1.2408e-03, -5.1476e-05, 1.0582e-06),
}  # fmt: skip


def rows(d7, d14, d20, d22):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-21.4006, 1.0, (2.0017, 20.6)),  # 1
        (28.6212, 1.0, None),
        (0.0, 9.0, (1.90366, 31.32)),
        (0.0, 0.2, None),
        (10.7728, 0.1, (1.63387, 23.38)),  # 5
        (13.2141, 3.5, (1.7432, 49.34)),
        (-19.2598, d7, None),
        (50.8795, 0.5, (2.0033, 28.27)),
        (5.8104, 1.9, None),
        (-371.6962, 0.6, (1.53071, 55.69)),  # 10
        (10.2078, 0.6, (1.763, 15.8)),
        (16.0684, 0.15, None),
        (13.1529, 1.3, (1.94595, 17.98)),
        (44.9015, d14, None),
        (0.0, -0.3, None),  # 15: stop
        (8.8165, 2.6, (1.8061, 40.92)),
        (-10.3548, 0.15, None),
        (-26.2808, 1.6, (1.7432, 49.34)),
        (-8.6692, 0.5, (1.94595, 17.98)),
        (-215.4425, d20, None),  # 20
        (9.9165, 0.6, (1.7725, 49.6)),
        (4.0437, d22, None),
        (-128.1582, 0.5, (1.94595, 17.98)),
        (11.9548, 3.0, (1.58313, 59.38)),
        (-5.3287, 2.1799, None),  # 25
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.40332, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
