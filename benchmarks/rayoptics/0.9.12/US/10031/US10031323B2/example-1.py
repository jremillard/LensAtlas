"""US10031323B2/example-1: zoom lens, 13 elements, 16.09 to 75.78 mm, f/2.07 to 6. RayOptics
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
STOP = 20

POSITIONS = {  # focal length, F-number, half field, d5, d11, d20, d23, d25
    1: (16.09, 2.07, 36.26, 0.58, 24.56, 2.63, 7.27, 15.19),
    2: (41.83, 5.15, 18.01, 12.48, 7.3, 7.73, 4.13, 27.94),
    3: (75.78, 6.0, 10.17, 22.7, 1.39, 17.32, 2.17, 26.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (5698.19, 1.68666e-06, -9.06463e-09, 2.71886e-10, -1.17899e-12),
    12: (-0.508067, 1.27424e-05, 5.68407e-09, 3.97908e-10, 0.0),
    14: (-0.512841, -1.4583e-05, -2.79382e-08, -2.06681e-09, 6.24676e-12),
    24: (0.0, -4.03606e-05, 8.1432e-08, -7.37539e-10, 2.06121e-12),
}  # fmt: skip


def rows(d5, d11, d20, d23, d25):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.63, 2.0, (1.94595, 18)),  # 1
        (56.329, 4.84, (1.6968, 55.5)),
        (118.394, 0.15, None),
        (37.508, 5.23, (1.6968, 55.5)),
        (135.72, d5, None),  # 5
        (111.098, 1.2, (1.883, 40.8)),
        (13.991, 7.31, None),
        (-34.445, 0.9, (1.804, 46.6)),
        (29.297, 0.12, None),
        (25.901, 3.36, (2.00178, 19.3)),  # 10
        (924.715, d11, None),
        (13.866, 6.19, (1.76802, 49.2)),
        (116.21, 0.12, None),
        (16.899, 0.52, (1.84666, 23.8)),
        (10.637, 5.09, None),  # 15
        (20.341, 3.92, (1.59282, 68.6)),
        (-32.483, 0.15, None),
        (-30.949, 0.7, (1.92286, 20.9)),
        (-86.436, 1.34, None),
        (0.0, d20, None),  # 20: stop
        (795.325, 0.7, (1.6968, 55.5)),
        (17.43, 2.29, (1.68893, 31.1)),
        (26.588, d23, None),
        (19.148, 4.35, (1.48749, 70.2)),
        (187.841, d25, None),  # 25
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
