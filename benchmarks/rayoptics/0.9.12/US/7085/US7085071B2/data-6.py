"""US7085071B2/data-6: zoom lens, 9 elements, 5.004 to 14.598 mm, f/2.84 to 3.64. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d8, d11, d14, d17
    1: (5.00359, 2.8371, 32.8, 0.89636, 6.96426, 7.10397, 1.19908, 4.50865),
    2: (8.70107, 2.9921, 19.6, 4.65046, 3.20337, 5.09174, 3.51609, 4.20999),
    3: (14.59781, 3.6383, 11.6, 6.86473, 0.99606, 0.99909, 10.31281, 1.49972),
}

ASPHERES = {  # surface: K, A4, A6, A8
    1: (0.0, 2.98e-04, -1.8009e-06, 6.3574e-09),
    3: (0.0, -3.1272e-04, -1.8231e-06, -3.2028e-08),
    5: (0.0, 1.1475e-03, -2.2166e-05, 2.6509e-07),
    6: (0.0, 6.0242e-04, 1.2705e-05, -6.3903e-07),
    12: (0.0, 1.3506e-04, -1.0082e-05, 2.6974e-07),
    15: (0.0, -3.7663e-04, 8.2582e-06, -2.8872e-07),
}  # fmt: skip


def rows(d4, d8, d11, d14, d17):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14.4447, 12.5, (1.58423, 30.49)),  # 1
        (0.0, 0.15, None),
        (8.0527, 3.0, (1.58313, 59.38)),
        (-126.7237, d4, None),
        (-21.501, 0.9, (1.58313, 59.38)),  # 5
        (4.2823, 1.2981, None),
        (6.2089, 1.1, (1.84666, 23.78)),
        (7.351, d8, None),
        (0.0, 0.9, None),  # 9: stop
        (12.4056, 1.0, (1.6968, 55.53)),  # 10
        (44.232, d11, None),
        (125.2942, 2.2991, (1.7432, 49.34)),
        (-6.2522, 0.7, (1.84666, 23.78)),
        (-12.5341, d14, None),
        (7.1355, 2.3, (1.58313, 59.38)),  # 15
        (0.0, 0.7, (1.84666, 23.78)),
        (17.7188, d17, None),
        (0.0, 1.05, (1.54771, 62.84)),
        (0.0, 0.8, None),
        (0.0, 0.8, (1.51633, 64.14)),  # 20
        (0.0, 1.0, None),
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
