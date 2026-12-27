"""US8587876B2/example-6: zoom lens, 9 elements, 4.89 to 23.4 mm, f/3.5 to 6.97. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d14, d16, d18
    1: (4.89, 3.5, 44.04, 19.3, 6.18, 1.16, 2.54),
    2: (10.8, 5.76, None, 9.24, 7.09, 10.47, 2.35),
    3: (23.4, 6.97, None, 0.71, 14.92, 13.24, 0.4),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.92254e-03, -3.05452e-05, 2.95162e-07, -1.96811e-10),
    2: (0.0, 3.00358e-04, 5.85037e-05, -2.09886e-06, 1.94417e-08),
    5: (0.0, -7.55038e-04, 6.27574e-06, 0.0, 0.0),
    6: (0.0, -5.69667e-04, 7.47124e-07, 0.0, 0.0),
    10: (0.0, -1.1664e-04, -5.81051e-06, 8.88556e-07, 6.10606e-09),
    11: (0.0, 3.62002e-04, -1.98208e-06, 6.94737e-07, 3.69823e-08),
    16: (0.0, 7.91854e-04, -1.78713e-05, 1.3793e-06, 0.0),
    18: (0.0, 1.3515e-03, 5.19416e-05, -1.13501e-06, 0.0),
    19: (0.0, -1.99872e-04, 8.28693e-06, 0.0, 0.0),
    20: (0.0, -2.69595e-03, 7.85161e-05, -5.57333e-07, 0.0),
}  # fmt: skip


def rows(d8, d14, d16, d18):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-8.064, 0.97, (1.5311, 55.91)),  # 1
        (7.911, 2.31, None),
        (0.0, 7.0, (1.883, 40.8)),
        (0.0, 0.3, None),
        (38.761, 1.42, (1.63493, 23.9)),  # 5
        (-17.817, 0.1, None),
        (115.199, 0.5, (1.738, 32.26)),
        (19.007, d8, None),
        (0.0, 0.7, None),  # 9: stop
        (7.442, 3.5, (1.497, 81.54)),  # 10
        (-16.608, 0.1, None),
        (12.189, 2.25, (1.5588, 62.55)),
        (-38.244, 0.5, (1.72825, 28.46)),
        (10.486, d14, None),
        (-7.127, 0.5, (1.48749, 70.23)),  # 15
        (117.173, d16, None),
        (-12.335, 0.96, (1.5311, 55.91)),
        (-6.212, d18, None),
        (22.356, 2.69, (1.5311, 55.91)),
        (-15.107, 0.35, None),  # 20
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),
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
