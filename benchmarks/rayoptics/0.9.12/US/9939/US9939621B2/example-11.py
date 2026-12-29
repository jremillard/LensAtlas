"""US9939621B2/example-11: zoom lens, 9 elements, 10.2 to 29.4 mm, f/3.6 to 6.4. RayOptics 0.9.12.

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
    1: (10.2, 3.6, 38.1, 18.51, 1.57, 5.36, 13.268895),
    2: (20.0, None, None, 6.32, 6.56, 8.74, 13.360058),
    3: (29.4, 6.4, 15.2, 2.14, 11.21, 11.31, 13.204399),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -3.833e-04, 9.067e-06, -6.487e-08, 7.866e-11),
    4: (0.0, -5.554e-04, 8.416e-06, -3.144e-08, -7.595e-10),
    7: (0.0, -6.517e-05, -1.259e-06, 3.629e-08, 8.838e-11),
    14: (0.0, 8.336e-04, -3.542e-05, 1.312e-07, 3.038e-08),
    15: (0.0, 1.164e-03, -4.103e-05, 8.025e-07, -4.76e-09),
    16: (0.0, 1.801e-04, 1.181e-06, -3.912e-08, 1.795e-11),
    17: (0.0, 1.621e-04, 1.593e-06, -2.352e-08, -1.206e-10),
}  # fmt: skip


def rows(d6, d13, d15, d17):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (131.926, 0.8, (1.618, 63.3)),  # 1
        (9.887, 2.207, None),
        (22.899, 1.0, (1.623, 58.2)),
        (9.089, 0.862, None),
        (11.594, 1.892, (2.001, 25.5)),  # 5
        (17.515, d6, None),
        (15.735, 3.218, (1.619, 63.9)),
        (-10.904, 0.8, (1.603, 38)),
        (-75.326, 2.678, None),
        (0.0, 1.5, None),  # 10: stop
        (16.112, 0.8, (1.583, 46.5)),
        (6.544, 2.114, (1.498, 82.6)),
        (-31.376, d13, None),
        (39.745, 0.8, (1.619, 63.9)),
        (10.56, d15, None),  # 15
        (-23.03, 2.584, (1.517, 63.9)),
        (-10.518, d17, None),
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
