"""US7679837B2/example-3: zoom lens, 15 elements, 4.797 to 95.933 mm, f/2.88 to 4.42. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d22, d25, d31
    1: (4.797, 2.88, 38.3975, 1.017, 24.148, 2.921, 2.272, 0.601792),
    2: (21.441, 4.384, None, 15.739, 3.836, 20.875, 12.456, 0.60445),
    3: (95.933, 4.422, None, 51.964, 2.0, 19.869, 5.816, 0.605241),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    9: (0.0, -4.1296e-05, 2.1411e-08, 5.3737e-09, -1.2983e-10),
    16: (0.0, -4.8761e-05, 1.9174e-07, -1.177e-08, 2.1841e-10),
    21: (0.0, -1.4137e-03, -2.1858e-05, -2.2985e-07, 1.1814e-08),
    22: (0.0, -1.0946e-03, -1.8655e-05, 3.7243e-07, 5.6586e-09),
    26: (0.0, 6.6053e-05, 4.0325e-05, -2.9779e-06, 5.3581e-08),
    27: (0.0, 9.1371e-04, 5.0036e-07, -1.9752e-06, 3.2864e-08),
}  # fmt: skip


def rows(d5, d14, d22, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (99.043, 1.6, (1.8061, 40.7)),  # 1
        (40.392, 6.327, (1.497, 81.6)),
        (-331.403, 0.511, None),
        (40.706, 4.986, (1.48749, 70.5)),
        (772.213, d5, None),  # 5
        (47.222, 1.001, (1.84666, 23.8)),
        (9.822, 2.858, None),
        (35.262, 1.008, (1.81359, 25.7)),
        (14.887, 3.127, None),
        (-15.29, 1.356, (1.58913, 61.2)),  # 10
        (12.374, 3.431, (1.84666, 23.8)),
        (-20.372, 1.904, None),
        (-10.2, 0.823, (1.62041, 60.4)),
        (-37.16, d14, None),
        (0.0, 1.3, None),  # 15: stop
        (8.816, 5.447, (1.58913, 61.2)),
        (-92.48, 0.311, None),
        (21.242, 3.832, (1.497, 81.6)),
        (-7.998, 3.69, (1.90366, 31.3)),
        (-81.953, 2.23, None),  # 20
        (22.001, 1.214, (1.53048, 55.7)),
        (17.485, d22, None),
        (28.12, 2.378, (1.5168, 64.2)),
        (-16.094, 1.358, (1.92286, 20.9)),
        (-21.692, d25, None),  # 25
        (-12.169, 2.371, (1.6028, 28.3)),
        (-13.01, 0.376, None),
        (0.0, 0.6, (1.5168, 64.2)),
        (0.0, 0.1, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 30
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
