"""US9557542B2/example-7: zoom lens, 13 elements, 14.61 to 145.8 mm, f/4.56 to 6.42. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d25
    1: (14.61, 4.56, 41.7875, 0.5, 32.84, 2.0, 27.75),
    2: (26.12, 5.14, None, 0.51, 14.42, 14.36, 23.25),
    3: (46.19, 6.29, None, 8.19, 6.73, 26.28, 21.89),
    4: (82.45, 6.42, None, 18.21, 2.13, 35.59, 23.99),
    5: (145.8, 6.42, None, 33.87, 1.5, 13.06, 46.72),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (0.0, -2.74204e-04, 1.01592e-06, -4.56439e-09),
    9: (0.0, -2.11236e-04, 7.19955e-07, -2.98226e-09),
    13: (0.0, -8.01945e-05, 4.90205e-07, 0.0),
    15: (-0.897, 2.86935e-05, 4.98253e-08, -1.30933e-10),
    16: (0.0, 3.08701e-05, -1.44923e-07, 0.0),
    20: (0.0, -4.33016e-05, -1.4128e-07, 0.0),
    21: (0.0, 1.98329e-05, 5.9087e-08, 0.0),
    24: (0.0, 3.43015e-05, 1.85565e-07, 0.0),
    25: (0.0, 2.5686e-05, 1.74457e-07, 0.0),
}  # fmt: skip


def rows(d5, d13, d21, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.124, 0.8, (2.00069, 25.46)),  # 1
        (58.513, 3.9, (1.497, 81.61)),
        (-163.59, 0.1, None),
        (46.549, 2.53, (1.72916, 54.68)),
        (183.798, d5, None),  # 5
        (206.499, 0.9, (1.91082, 35.25)),
        (13.421, 7.11, None),
        (370.353, 0.8, (1.85135, 40.1)),
        (22.642, 0.84, None),
        (54.879, 2.45, (1.95906, 17.47)),  # 10
        (-42.769, 0.55, None),
        (-43.169, 0.8, (1.8061, 40.92)),
        (-593.147, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (13.46, 3.61, (1.58313, 59.38)),  # 15
        (-84.873, 3.93, None),
        (59.664, 1.83, (1.497, 81.61)),
        (-28.421, 0.8, (1.91082, 35.25)),
        (14.228, 0.42, None),
        (14.981, 3.3, (1.58313, 59.38)),  # 20
        (-20.665, d21, None),
        (112.0, 0.8, (1.6516, 58.55)),
        (15.437, 1.46, None),
        (19.773, 3.14, (1.52542, 55.78)),
        (70.0, d25, None),  # 25
        (0.0, 2.66, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
