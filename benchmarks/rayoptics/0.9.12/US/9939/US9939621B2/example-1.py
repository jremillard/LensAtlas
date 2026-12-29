"""US9939621B2/example-1: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d6, d13, d15, d17
    1: (10.3, 3.56, 38.5, 17.948, 1.6, 5.138, 13.24129),
    2: (18.383, None, None, 7.23, 6.325, 7.347, 13.205205),
    3: (29.1, 5.66, 15.7, 2.253, 11.865, 10.568, 13.146037),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.341e-04, 4.946e-06, -2.851e-08, 0.0),
    4: (0.0, -1.733e-04, 4.608e-06, -2.877e-09, -4.422e-10),
    7: (0.0, -6.445e-05, -1.03e-06, 3.176e-08, 1.259e-11),
    14: (0.0, 5.106e-04, -1.42e-05, -1.448e-07, 1.178e-08),
    15: (0.0, 7.701e-04, -1.866e-05, 1.925e-07, 0.0),
    16: (0.0, 1.161e-04, 1.252e-06, -3.371e-08, 1.439e-10),
    17: (0.0, 1.152e-04, 1.558e-06, -2.62e-08, 8.016e-11),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (72.401, 0.8, (1.603, 65.44)),  # 1
        (8.933, 3.247, None),
        (81.43, 1.0, (1.623, 58.163)),
        (14.381, 0.217, None),
        (11.61, 2.3, (2.001, 25.455)),  # 5
        (16.466, d6, None),
        (17.188, 2.688, (1.623, 58.163)),
        (-8.884, 0.8, (1.603, 38.028)),
        (-46.602, 1.5, None),
        (0.0, 2.989, None),  # 10: stop
        (18.062, 0.8, (1.583, 46.422)),
        (6.945, 3.024, (1.498, 82.57)),
        (-30.319, d13, None),
        (95.105, 0.8, (1.623, 58.163)),
        (11.725, d15, None),  # 15
        (-30.246, 2.9, (1.583, 59.46)),
        (-11.506, d17, None),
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
    lens = build(table, focal / (f_number or 4), angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
