"""US7177094B2/example-8: zoom lens, 9 elements, 6.007 to 14.498 mm, f/2.84 to 4.31. RayOptics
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
STOP = 8  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15
    1: (6.00723, 2.8379, 32.7, 13.98735, 1.39974, 7.26137),
    2: (9.32846, 3.5413, 21.5, 7.36539, 9.60703, 5.6911),
    3: (14.49784, 4.3096, 13.9, 1.49963, 5.93291, 15.21593),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, -4.716e-05, -7.1255e-07, -6.5873e-09),
    9: (0.0, -2.1357e-04, -2.1714e-06, -1.6484e-07),
    16: (0.0, -1.4451e-04, 1.3508e-06, -6.3819e-08),
}  # fmt: skip


def rows(d7, d13, d15):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.1761, 1.2, (1.7859, 44.2)),  # 1
        (8.5695, 2.9, None),
        (0.0, 12.5, (1.7859, 44.2)),
        (0.0, 0.3, None),
        (-46.5888, 0.9, (1.58267, 46.42)),  # 5
        (10.3343, 1.9, (1.84666, 23.78)),
        (26.0699, d7, None),
        (0.0, 1.0, None),  # 8: stop
        (6.0465, 2.5, (1.7432, 49.34)),
        (13.0, 0.7, (1.84666, 23.78)),  # 10
        (5.63, 0.8, None),
        (15.1088, 1.5, (1.72916, 54.68)),
        (-28.7654, d13, None),
        (12.4863, 1.4, (1.48749, 70.23)),
        (17.7361, d15, None),  # 15
        (24.3278, 2.1, (1.7432, 49.34)),
        (-12.0, 0.8, (1.78472, 25.68)),
        (-75.9792, 0.66, None),
        (0.0, 1.44, (1.54771, 62.84)),
        (0.0, 0.8, None),  # 20
        (0.0, 0.6, (1.51633, 64.14)),
        (0.0, 1.36, None),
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
