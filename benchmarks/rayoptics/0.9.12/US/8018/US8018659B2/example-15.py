"""US8018659B2/example-15: zoom lens, 14 elements, 6.053 to 29.958 mm, f/4.04 to 6.03. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d9, d14, d17, d22, d24
    1: (6.05277, 4.0425, 38.4, 0.59649, 8.84912, 7.14286, 3.54736, 5.34215),
    2: (13.5339, 4.5176, 16.0, 5.36101, 4.0968, 4.6441, 4.87106, 6.51258),
    3: (29.95828, 6.0291, 7.2, 8.15085, 1.29474, 0.69974, 13.83328, 1.49937),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (-0.3198, 7.0812e-05, -3.7266e-06, 5.5289e-08),
    6: (0.0895, -1.2037e-04, 9.9952e-06, -2.5704e-07),
    7: (-0.06, 9.3083e-06, -8.5596e-07, -1.1449e-08),
    12: (-0.318, 1.0698e-03, -1.4595e-04, 7.019e-06),
    13: (-1.0, 2e-04, 0.0, 0.0),
    14: (2.4959, 7.8292e-04, -1.1366e-04, 6.5409e-06),
    18: (-0.5894, 7.7905e-05, 1.1782e-05, -2.0278e-07),
    19: (-0.7348, 2.8188e-04, 9.8333e-06, -1.0652e-07),
    23: (-0.6984, -1.3174e-05, 9.8051e-06, -2.7387e-07),
}  # fmt: skip


def rows(d9, d14, d17, d22, d24):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.8861, 1.0, (2.14352, 17.77)),  # 1
        (10.4019, 2.0, None),
        (0.0, 9.8, (2.14352, 17.77)),
        (0.0, 0.2, None),
        (43.1266, 0.1, (1.63494, 23.22)),  # 5
        (23.3838, 2.4, (1.8061, 40.92)),
        (-29.3975, 0.15, None),
        (19.1461, 1.8, (1.8061, 40.92)),
        (-118.3339, d9, None),
        (-33.0995, 0.5, (1.816, 46.62)),  # 10
        (11.0007, 0.9, None),
        (-14.1728, 0.6, (1.6935, 53.21)),
        (8.6979, 0.5, (1.73, 16.5)),
        (41.5907, d14, None),
        (0.0, 0.7, None),  # 15: stop
        (23.2704, 1.0, (1.58913, 61.14)),
        (-39.5668, d17, None),
        (9.3228, 2.5, (1.83481, 42.71)),
        (-35.2849, 0.15, None),
        (16.5137, 1.6, (1.6968, 55.53)),  # 20
        (-18.9795, 0.5, (2.00069, 25.46)),
        (7.8715, d22, None),
        (11.9382, 1.6, (1.5254, 56.25)),
        (-81.9589, d24, None),
        (-7.8192, 0.6, (2.14352, 17.77)),  # 25
        (-15.1015, 2.0, (1.51633, 64.14)),
        (-7.1048, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.8002, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
