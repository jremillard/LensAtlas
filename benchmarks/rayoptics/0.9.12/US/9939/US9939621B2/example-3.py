"""US9939621B2/example-3: zoom lens, 9 elements, 10.3 to 29.1 mm, f/3.56 to 5.66. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16, d18
    1: (10.3, 3.56, 38.5, 18.137, 1.6, 5.189, 13.303709),
    2: (18.663, None, None, 7.139, 6.535, 7.498, 13.306255),
    3: (29.1, 5.66, 15.7, 2.319, 12.018, 10.589, 13.308762),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.154e-06, 3.285e-06, -2.143e-08, 0.0),
    4: (0.0, -3.977e-06, 3.056e-06, 9.547e-09, -4.065e-10),
    7: (0.0, -5.971e-05, -1.038e-06, 6.985e-08, -1.544e-09),
    15: (0.0, 5.899e-04, -2.242e-05, 3.797e-07, -1.428e-09),
    16: (0.0, 8.486e-04, -2.24e-05, 2.918e-07, 0.0),
    17: (0.0, 9.517e-05, 3.227e-06, -6.273e-08, 2.917e-10),
    18: (0.0, 9.73e-05, 2.655e-06, -3.199e-08, 6.854e-11),
}  # fmt: skip


def rows(d6, d14, d16, d18):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (81.55, 0.8, (1.603, 65.44)),  # 1
        (9.681, 3.069, None),
        (328.483, 1.0, (1.623, 58.163)),
        (14.895, 0.345, None),
        (11.373, 2.2, (2.001, 25.455)),  # 5
        (16.225, d6, None),
        (17.158, 2.493, (1.619, 63.854)),
        (-13.864, 0.157, None),
        (-13.612, 0.8, (1.648, 33.723)),
        (-40.184, 1.5, None),  # 10
        (0.0, 2.911, None),  # 11: stop
        (17.888, 0.8, (1.583, 46.422)),
        (6.85, 3.05, (1.498, 82.57)),
        (-29.219, d14, None),
        (62.039, 0.8, (1.623, 58.163)),  # 15
        (11.5, d16, None),
        (-26.508, 2.9, (1.583, 59.46)),
        (-11.123, d18, None),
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
