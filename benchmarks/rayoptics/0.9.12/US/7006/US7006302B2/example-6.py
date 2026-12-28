"""US7006302B2/example-6: zoom lens, 8 elements, 39.3 to 145 mm, f/6 to 13.46. RayOptics 0.9.12.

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
    1: (39.3, 6.0, 28.0, 5.0, 12.31, 8.01),
    2: (75.5, 9.62, 15.54, 12.36, 6.7, 24.82),
    3: (145.0, 13.46, 8.34, 22.27, 1.2, 49.06),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    11: (0.0, 2.29392e-04, 5.36754e-06, 4.12089e-07, -7.80776e-09),
    12: (0.0, 4.39654e-04, 5.73833e-06, 4.82773e-07, -2.32232e-09),
    13: (0.0, -4.89087e-05, -3.99395e-06, 7.75429e-08, -3.04718e-10),
    14: (0.0, -1.67127e-04, -3.42909e-06, 3.93583e-08, -8.84275e-11),
}  # fmt: skip


def rows(d4, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-19.527, 1.2, (1.84666, 23.78)),  # 1
        (-25.488, 0.2, None),
        (25.352, 3.07, (1.497, 81.54)),
        (-53.72, d4, None),
        (0.0, 1.2, None),  # 5: stop
        (-18.8, 1.0, (1.8061, 40.92)),
        (8.751, 1.99, (1.62004, 36.26)),
        (89.311, 0.5, None),
        (10.487, 2.8, (1.54814, 45.79)),
        (-38.503, 0.76, None),  # 10
        (-136.104, 2.07, (1.58313, 59.38)),
        (-21.007, d12, None),
        (-44.573, 2.5, (1.52542, 55.78)),
        (-57.663, 2.68, None),
        (-11.167, 1.5, (1.7725, 49.6)),  # 15
        (-190.231, d16, None),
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
