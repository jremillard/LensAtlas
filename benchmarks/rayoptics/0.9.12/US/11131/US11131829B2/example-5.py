"""US11131829B2/example-5: zoom lens, 18 elements, 18.51 to 193.98 mm, f/3.73 to 6.5. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d22, d24, d32
    1: (18.51, 3.73, 36.43, 0.9, 22.74, 3.02, 3.9, 2.86, 13.43),
    2: (59.64, 5.46, 12.9, 24.06, 7.67, 1.56, 3.56, 4.66, 31.04),
    3: (193.98, 6.5, 4.03, 47.27, 2.04, 1.12, 7.39, 1.26, 44.18),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 9.14513e-06, -7.38095e-09, -3.14416e-11, 7.39203e-13),
    12: (0.0, -2.35381e-06, -9.69249e-09, -4.92156e-10, 3.3404e-12),
    22: (0.0, 2.25602e-05, -3.52908e-09, -2.79217e-09, 2.25558e-11),
    23: (0.0, -2.10517e-05, 1.04625e-07, -6.00169e-09, 6.71029e-11),
}  # fmt: skip


def rows(d5, d13, d19, d22, d24, d32):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (78.949, 1.5, (1.95375, 32.3)),  # 1
        (50.903, 7.17, (1.497, 81.5)),
        (-620.866, 0.15, None),
        (46.738, 5.7, (1.497, 81.5)),
        (236.016, d5, None),  # 5
        (105.709, 1.4, (1.8322, 40.1)),
        (12.251, 4.69, None),
        (-29.774, 0.9, (1.91082, 35.3)),
        (37.94, 0.15, None),
        (26.634, 4.79, (1.89286, 20.4)),  # 10
        (-36.784, 1.13, None),
        (-17.526, 0.9, (1.8322, 40.1)),
        (-30.108, d13, None),
        (0.0, 1.0, None),  # 14: stop
        (32.905, 2.27, (1.84666, 23.9)),  # 15
        (777.503, 3.11, None),
        (28.334, 5.63, (1.48749, 70.2)),
        (-28.058, 3.42, (2.00069, 25.5)),
        (73.118, d19, None),
        (19.291, 0.8, (1.762, 40.1)),  # 20
        (10.857, 4.3, (1.58313, 59.4)),
        (-37.578, d22, None),
        (25.814, 2.86, (1.4971, 81.6)),
        (-90.644, d24, None),
        (36.367, 0.8, (1.90366, 31.3)),  # 25
        (13.288, 2.67, None),
        (-43.322, 5.31, (1.75211, 25.1)),
        (-9.967, 0.8, (1.85135, 40.1)),
        (-109.873, 3.67, None),
        (28.509, 6.97, (1.5927, 35.3)),  # 30
        (-36.033, 1.0, (1.8061, 33.3)),
        (1368.702, d32, None),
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
