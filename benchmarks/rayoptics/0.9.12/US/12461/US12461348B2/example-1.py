"""US12461348B2/example-1: zoom lens, 16 elements, 10.33 to 19.39 mm, f/4.08 to 4.12. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d9, d10, d12, d27
    1: (10.33, 4.08, 61.36, 24.06, 3.18, 4.97, 3.36),
    2: (15.0, 4.08, 55.26, 9.31, 3.92, 4.23, 11.64),
    3: (19.39, 4.12, 48.13, 2.42, 3.78, 4.37, 19.44),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 2.59429e-06, -2.61399e-08, 5.21697e-11, -5.59197e-14, 3.27515e-17, -8.57311e-21),
    2: (-0.876022, 9.21103e-06, -3.58438e-08, -4.52147e-11, 2.92832e-13, -4.25258e-16, 2.03592e-19),
    20: (0.0, 2.45229e-05, -3.72036e-08, -1.088e-09, 1.0397e-11, -1.91023e-14, 0.0),
    26: (0.0, 1.66615e-04, -1.90317e-06, 1.2323e-08, -9.41453e-11, 4.39584e-13, 0.0),
    27: (0.0, 1.69532e-04, -1.38711e-06, 4.53596e-09, -6.87436e-12, 2.41668e-14, 0.0),
}  # fmt: skip


def rows(d9, d10, d12, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (37.0, 3.0, (1.58313, 59.4)),  # 1
        (17.814, 12.2, None),
        (52.582, 1.23, (1.91082, 35.2)),
        (17.849, 5.54, None),
        (30.037, 1.15, (1.59282, 68.6)),  # 5
        (18.728, 9.86, None),
        (-28.561, 1.1, (1.43875, 94.7)),
        (33.065, 4.99, (1.883, 40.8)),
        (-88.917, d9, None),
        (0.0, d10, None),  # 10: stop
        (76.538, 1.86, (1.72047, 34.7)),
        (-170.686, d12, None),
        (21.236, 0.69, (1.8081, 22.8)),
        (10.223, 4.67, (1.673, 38.3)),
        (101.506, 0.8, None),  # 15
        (-48.763, 0.55, (1.883, 40.8)),
        (13.497, 2.73, (1.92286, 20.9)),
        (39.963, 0.35, None),
        (19.54, 5.55, (1.497, 81.5)),
        (-31.043, 0.15, None),  # 20
        (18.566, 0.64, (2.0509, 26.9)),
        (11.089, 7.99, (1.497, 81.5)),
        (-43.632, 0.35, None),
        (22.204, 0.9, (1.883, 40.8)),
        (16.576, 5.56, None),  # 25
        (-26.667, 1.9, (1.854, 40.4)),
        (-55.445, d27, None),
        (-497.495, 7.36, (1.497, 81.5)),
        (-33.423, 12.13, None),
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
