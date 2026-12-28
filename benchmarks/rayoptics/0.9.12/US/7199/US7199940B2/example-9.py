"""US7199940B2/example-9: zoom lens, 15 elements, 5.82 to 44.23 mm, f/2.78 to 3.99. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d25, d31
    1: (5.82, 2.78, 32.705, 1.6, 21.4272, 9.5165, 2.6565, 0.805897),
    2: (16.27, 3.16, 12.2, 13.1903, 9.8382, 4.4212, 10.2994, 0.805928),
    3: (30.0, 3.51, 6.655, 18.5369, 5.8813, 3.8763, 14.5032, 0.805778),
    4: (44.23, 3.99, 4.52, 20.037, 2.9902, 3.9143, 20.1783, 0.805888),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    21: (0.0, -6.9258e-05, 9.755e-07, -5.9311e-08, 1.1428e-09),
}  # fmt: skip


def rows(d5, d13, d20, d25, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.1853, 1.3, (1.84666, 23.78)),  # 1
        (35.409, 5.3, (1.6968, 55.52)),
        (-407.7267, 0.1, None),
        (23.0223, 3.65, (1.49782, 82.52)),
        (57.0441, d5, None),  # 5
        (29.6267, 1.1, (1.83481, 42.72)),
        (8.4583, 2.9, None),
        (-32.8579, 1.35, (1.713, 53.85)),
        (7.7756, 0.45, None),
        (8.6226, 3.1, (1.84666, 23.78)),  # 10
        (205.211, 0.95, None),
        (-12.2779, 1.2, (1.713, 53.85)),
        (-70.5745, d13, None),
        (0.0, 0.5, None),  # 14: stop
        (17.5772, 0.9, (1.8061, 40.94)),  # 15
        (9.9998, 3.2, (1.49782, 82.52)),
        (-33.2983, 0.55, None),
        (17.578, 2.0, (1.48749, 70.24)),
        (-50.487, 0.9, (1.56384, 60.69)),
        (50.3217, d20, None),  # 20
        (18.8065, 2.5, (1.58913, 61.24)),
        (-36.7072, 1.6, None),
        (59.1905, 1.2, (1.834, 37.17)),
        (9.7003, 2.5, (1.48749, 70.24)),
        (-70.4858, d25, None),  # 25
        (32.9648, 1.45, (1.48749, 70.24)),
        (100.2276, 2.8001, None),
        (0.0, 2.7, (1.54437, 70.51)),
        (0.0, 1.69, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
