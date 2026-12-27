"""US8238035B2/example-2: zoom lens, 15 elements, 14.28 to 147.01 mm, f/4.08 to 5.77. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d16, d21, d27
    1: (14.28, 4.08, 40.2, 0.5, 2.143, 14.915, 3.121, 7.972, 13.311),
    2: (45.73, 5.01, None, 23.464, 2.672, 6.807, 1.808, 3.145, 31.519),
    3: (147.01, 5.77, None, 42.341, 4.96, 1.588, 1.2, 0.81, 50.022),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, 2.6448e-05, -4.4129e-07, 4.8858e-09, -1.8849e-11),
    17: (-0.6889, -2.1087e-05, 1.2141e-07, 9.1046e-12, -4.2408e-14),
    18: (-12.3523, -6.3481e-06, 1.7798e-07, 1.1496e-11, 1.1345e-13),
    22: (0.0, -2.1321e-05, 7.3064e-08, 1.036e-11, 1.0706e-13),
    23: (0.0, 4.1435e-05, -4.2885e-08, -1.1561e-11, -1.068e-13),
}  # fmt: skip


def rows(d6, d13, d15, d16, d21, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (75.164, 2.1, (1.8, 29.84)),  # 1
        (42.751, 0.2, None),
        (41.65, 7.1, (1.497, 81.54)),
        (-243.697, 0.15, None),
        (40.836, 3.7, (1.618, 63.33)),  # 5
        (73.404, d6, None),
        (150.882, 0.1, (1.5218, 51.16)),
        (124.799, 1.2, (1.883, 40.8)),
        (12.08, 4.009, None),
        (-23.277, 0.9, (1.7725, 49.6)),  # 10
        (33.739, 0.2, None),
        (24.195, 3.7, (1.84666, 23.78)),
        (-24.762, d13, None),
        (-15.321, 0.9, (1.72916, 54.68)),
        (-70.585, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (15.867, 5.0, (1.59201, 67.02)),
        (-46.84, 0.15, None),
        (22.584, 3.7, (1.618, 63.33)),
        (-132.885, 0.9, (1.85026, 32.27)),  # 20
        (15.736, d21, None),
        (15.981, 5.5, (1.497, 81.54)),
        (-18.389, 0.2, None),
        (-93.625, 7.121, (1.53172, 48.84)),
        (-10.087, 1.2, (1.83481, 42.71)),  # 25
        (14.591, 4.0, (1.71736, 29.52)),
        (-180.484, d27, None),
        (0.0, 4.082, (1.51633, 64.14)),
        (0.0, 0.745, None),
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
