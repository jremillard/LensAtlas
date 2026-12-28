"""US8928989B2/example-7: zoom lens, 12 elements, 5.13 to 48.6 mm, f/3.6 to 5.74. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d13, d21, d24, d26
    1: (5.13, 3.6, 33.31, 0.69, 4.06, 13.37, 10.39, 4.19, 0.503149),
    2: (14.47, 4.86, 14.99, 6.04, 1.1, 3.6, 16.25, 8.1, 0.497962),
    3: (48.6, 5.74, 4.56, 14.57, 0.06, -0.15, 26.49, 1.61, 0.501656),
}

ASPHERES = {  # surface: K, A4, A6, A8
    7: (-0.0122408, -7.64686e-05, 0.0, 0.0),
    14: (-1.76907, 7.06284e-05, 3.37752e-06, -2.21321e-07),
    15: (23734900.0, -1.08046e-04, 0.0, 0.0),
    19: (10.985, 1.34385e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d13, d21, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.911, 1.0, (1.84666, 23.9)),  # 1
        (20.801, 4.0, (1.618, 63.3)),
        (238.63, 0.1, None),
        (19.108, 2.6, (1.7725, 49.6)),
        (62.702, d5, None),  # 5
        (117.905, 0.8, (1.85135, 40.1)),
        (5.896, 3.6, None),
        (-11.312, 0.6, (1.883, 40.8)),
        (34.929, 0.1, None),
        (20.923, 1.8, (1.94595, 18)),  # 10
        (-30.404, d11, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, d13, None),
        (9.554, 2.3, (1.55332, 71.7)),
        (-12766.102, 1.0, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (9.588, 0.7, (1.84666, 23.9)),
        (7.082, 0.7, None),
        (19.688, 2.0, (1.55332, 71.7)),
        (-5.16, 0.6, (1.7725, 49.6)),  # 20
        (-13.876, d21, None),
        (12.12, 2.2, (1.7725, 49.6)),
        (30.4, 0.7, (1.94595, 18)),
        (18.947, d24, None),
        (0.0, 1.0, (1.51633, 64.1)),  # 25
        (0.0, d26, None),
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
