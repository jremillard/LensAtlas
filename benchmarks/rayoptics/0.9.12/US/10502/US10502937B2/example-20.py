"""US10502937B2/example-20: zoom lens, 13 elements, 3.88 to 56.99 mm, f/1.62 to 2.85. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d5, d11, d12, d17, d19
    1: (3.88, 1.62, 44.39, 0.6, 41.43, 11.89, 2.14, 7.9),
    2: (14.87, 2.5, None, 23.23, 18.8, 1.29, 7.03, 13.61),
    3: (56.99, 2.85, None, 40.76, 1.27, 1.2, 13.97, 6.76),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    8: (0.0, 2.99006e-04, -6.80181e-06, 7.46586e-08, -3.35157e-10),
    9: (0.0, 2.04324e-04, -7.27771e-06, 8.67538e-08, -4.05303e-10),
    13: (0.0, -4.49296e-06, 6.46834e-08, 0.0, 0.0),
    14: (0.0, 2.87299e-05, 4.39112e-08, 0.0, 0.0),
    18: (0.0, -4.90342e-05, 1.74426e-07, 0.0, 0.0),
    19: (0.0, -1.16616e-04, -7.34683e-07, 0.0, 0.0),
    20: (0.0, 7.27663e-06, -4.33891e-07, 0.0, 0.0),
    21: (0.0, 1.07199e-04, -5.82775e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d12, d17, d19):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (65.809, 1.6, (1.85478, 24.8)),  # 1
        (38.766, 7.95, (1.55032, 75.5)),
        (223.53, 0.25, None),
        (42.992, 4.85, (1.7725, 49.6)),
        (124.311, d5, None),  # 5
        (111.728, 1.0, (1.7725, 49.6)),
        (9.925, 6.5, None),
        (-20.833, 0.8, (1.8208, 42.71)),
        (21.858, 3.65, None),
        (53.779, 4.5, (1.85478, 24.8)),  # 10
        (-46.798, d11, None),
        (0.0, d12, None),  # 12: stop
        (19.827, 5.19, (1.80625, 40.91)),
        (-131.067, 2.97, None),
        (20.975, 0.93, (1.92119, 23.96)),  # 15
        (10.285, 4.75, (1.43875, 94.66)),
        (-27.23, d17, None),
        (-25.524, 1.0, (1.53071, 55.69)),
        (13.782, d19, None),
        (16.275, 5.0, (1.53071, 55.69)),  # 20
        (-27.265, 1.72, None),
        (20.023, 1.0, (1.85478, 24.8)),
        (7.838, 4.62, (1.6516, 58.55)),
        (-64.137, 1.9, None),
        (0.0, 1.66, (1.51633, 64.14)),  # 25
        (0.0, 1.1, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
