"""US8928989B2/example-2: zoom lens, 13 elements, 4.9 to 41.76 mm, f/3.29 to 6.07. RayOptics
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
    1: (4.9, 3.29, 34.25, 0.8, 4.56, 12.34, 1.65, 4.68, 8.55, 0.500129),
    2: (14.24, 4.69, 15.22, 8.56, 0.88, 4.83, 9.16, 8.13, 5.1, 0.485141),
    3: (41.76, 6.07, 5.3, 17.3, 0.81, 0.4, 13.59, 10.81, 2.42, 0.458433),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    7: (0.0, -5.94099e-05, -2.81478e-06, 1.22686e-07, -2.51021e-09),
    16: (-0.343698, -3.65178e-05, -7.24008e-07, 1.2083e-08, 0.0),
    17: (-30.2555, 2.39378e-05, 0.0, 0.0, 0.0),
    26: (0.0, -6.71413e-05, -5.68829e-07, 6.2134e-09, 0.0),
}  # fmt: skip


def rows(d5, d11, d15, d23, d25, d27, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (32.569, 1.2, (1.84666, 23.9)),  # 1
        (19.807, 3.6, (1.59282, 68.6)),
        (69.358, 0.11, None),
        (23.456, 2.7, (1.7725, 49.6)),
        (73.065, d5, None),  # 5
        (117.517, 1.2, (1.864, 40.6)),
        (6.215, 3.73, None),
        (-12.077, 0.7, (1.883, 40.8)),
        (30.45, 0.12, None),
        (18.308, 2.0, (1.92286, 18.9)),  # 10
        (-26.183, d11, None),
        (0.0, 8.0, None),
        (0.0, 0.69, None),
        (-25.508, 0.65, (1.7725, 49.6)),
        (-49.142, d15, None),  # 15
        (9.848, 2.1, (1.55332, 71.7)),
        (-34.828, 1.11, None),
        (0.0, 1.11, None),  # 18: stop
        (12.978, 0.65, (1.84666, 23.9)),
        (8.181, 1.63, None),  # 20
        (15.449, 2.9, (1.48749, 70.2)),
        (-8.986, 0.65, (1.883, 40.8)),
        (-14.14, d23, None),
        (-49.593, 0.8, (1.60311, 60.6)),
        (12.334, d25, None),  # 25
        (14.792, 3.0, (1.48749, 70.2)),
        (-15.612, d27, None),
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
