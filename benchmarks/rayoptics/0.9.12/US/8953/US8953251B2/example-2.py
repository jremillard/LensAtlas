"""US8953251B2/example-2: zoom lens, 13 elements, 5.22 to 88.67 mm, f/3.46 to 6.08. RayOptics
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
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d24, d26, d28
    1: (5.22, 3.46, 32.84, 0.55, 6.36, 18.27, 3.13, 10.41, 5.11),
    2: (15.21, 4.29, 14.29, 7.56, 0.75, 8.37, 13.03, 6.41, 9.11),
    3: (88.67, 6.08, 2.5, 17.07, 0.74, 0.42, 20.98, 11.87, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.137037, -1.21694e-04, -2.46723e-07, -2.29008e-08, -4.8284e-10),
    16: (0.353907, -1.71593e-04, 4.83183e-06, -2.00888e-07, -6.58057e-10),
    17: (0.0, -3.96853e-06, 6.51084e-06, -2.6972e-07, 0.0),
    21: (0.0, 1.75475e-04, 4.87085e-06, 1.4282e-08, 1.03278e-09),
}  # fmt: skip


def rows(d5, d11, d15, d24, d26, d28):
    """Surfaces 1 to 32: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.25, 0.88, (2.00069, 25.5)),  # 1
        (19.865, 4.75, (1.48749, 70.2)),
        (-114.524, 0.06, None),
        (20.305, 2.63, (1.883, 40.8)),
        (154.202, d5, None),  # 5
        (376.132, 0.81, (1.85135, 40.1)),
        (6.336, 3.5, None),
        (-11.8, 0.5, (1.883, 40.8)),
        (66.529, 0.19, None),
        (21.573, 1.88, (1.95906, 17.5)),  # 10
        (-39.247, d11, None),
        (0.0, 8.38, (1.834, 37.2)),
        (0.0, 1.25, None),
        (-23.619, 0.5, (1.48749, 70.2)),
        (-70.831, d15, None),  # 15
        (10.724, 2.63, (1.55332, 71.7)),
        (-37.728, 1.0, None),
        (0.0, 1.25, None),  # 18: stop
        (9.025, 0.63, (1.90366, 31.3)),
        (7.221, 2.25, None),  # 20
        (112.601, 4.0, (1.58313, 59.4)),
        (-5.531, 0.5, (1.83481, 42.7)),
        (-14.093, 0.75, None),
        (0.0, d24, None),
        (-77.506, 0.5, (1.80518, 25.4)),  # 25
        (45.811, d26, None),
        (17.841, 2.63, (1.60311, 60.6)),
        (-43.264, d28, None),
        (0.0, 0.38, (1.51633, 64.1)),
        (0.0, 1.63, None),  # 30
        (0.0, 0.63, (1.51633, 64.1)),
        (0.0, 0.5, None),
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
