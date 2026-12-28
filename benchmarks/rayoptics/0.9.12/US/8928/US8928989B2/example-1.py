"""US8928989B2/example-1: zoom lens, 13 elements, 4.43 to 41.71 mm, f/3.11 to 6.07. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d15, d23, d25, d27, d31
    1: (4.43, 3.11, 36.96, 0.5, 4.75, 12.8, 0.91, 5.56, 7.65, 0.510592),
    2: (16.29, 4.91, 13.38, 10.31, 0.94, 5.24, 8.47, 10.03, 3.18, 0.507309),
    3: (41.71, 6.07, 5.31, 17.16, 0.93, 0.32, 13.39, 10.79, 2.43, 0.511059),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -1.08503e-04, -6.19351e-06, 2.36397e-07, -1.20711e-08),
    16: (-0.471075, -5.10203e-05, 1.185e-07, -1.31444e-08, 0.0),
    17: (-18.7937, 3.60355e-05, 0.0, 0.0, 0.0),
    26: (0.0, -9.54239e-05, -9.58971e-07, 8.96786e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.442, 1.1, (1.84666, 23.9)),  # 1
        (18.14, 4.0, (1.48749, 70.2)),
        (58.222, 0.1, None),
        (21.74, 2.8, (1.7725, 49.6)),
        (88.35, d5, None),  # 5
        (88.743, 1.05, (1.84954, 40.1)),
        (5.649, 3.78, None),
        (-11.341, 0.6, (1.883, 40.8)),
        (24.462, 0.16, None),
        (17.486, 2.35, (1.92286, 18.9)),  # 10
        (-23.1, d11, None),
        (0.0, 8.0, (1.834, 37.2)),
        (0.0, 0.68, None),
        (-24.294, 0.6, (1.7725, 49.6)),
        (-41.535, d15, None),  # 15
        (8.978, 2.0, (1.55332, 71.7)),
        (-32.298, 1.02, None),
        (0.0, 1.02, None),  # 18: stop
        (11.955, 0.6, (1.84666, 23.9)),
        (7.462, 1.33, None),  # 20
        (14.272, 2.7, (1.48749, 70.2)),
        (-7.881, 0.61, (1.883, 40.8)),
        (-12.552, d23, None),
        (-46.317, 0.7, (1.60311, 60.6)),
        (11.13, d25, None),  # 25
        (12.732, 3.35, (1.48749, 70.2)),
        (-14.944, d27, None),
        (0.0, 0.3, (1.51633, 64.1)),
        (0.0, 1.5, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 30
        (0.0, d31, None),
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
