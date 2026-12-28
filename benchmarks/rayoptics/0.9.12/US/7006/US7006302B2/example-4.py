"""US7006302B2/example-4: zoom lens, 8 elements, 39.3 to 144.897 mm, f/6.21 to 13.22. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d12, d16
    1: (39.3, 6.21, 28.01, 3.97, 10.29, 8.0),
    2: (75.499, 9.14, 15.594, 10.46, 5.26, 24.74),
    3: (144.897, 13.22, 8.4, 17.45, 1.2, 52.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 9.61776e-05, 1.23651e-06, 2.19185e-07, -2.80117e-09),
    12: (0.0, 1.33994e-04, 2.56838e-06, 3.23412e-08, 2.45567e-09),
    13: (0.0, -1.39757e-04, -9.84806e-07, 2.88374e-08, -1.20626e-10),
    14: (0.0, -2.86007e-04, -6.72151e-07, 7.73451e-09, -6.20535e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-22.735, 1.2, (1.84666, 23.78)),  # 1
        (-29.696, 0.2, None),
        (20.526, 2.86, (1.497, 81.54)),
        (-160.87, d4, None),
        (0.0, 1.2, None),  # 5: stop
        (-39.947, 1.5, (1.847, 24)),
        (90.66, 0.85, None),
        (21.49, 3.21, (1.62465, 35.27)),
        (-7.035, 1.3, (1.788, 47.4)),
        (58.357, 0.3, None),  # 10
        (31.58, 4.09, (1.58313, 59.38)),
        (-12.658, d12, None),
        (-73.554, 3.3, (1.52542, 55.78)),
        (-140.034, 2.65, None),
        (-11.0, 1.5, (1.7725, 49.6)),  # 15
        (-376.267, d16, None),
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
