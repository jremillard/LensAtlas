"""US9110278B2/example-3: zoom lens, 16 elements, 11.3 to 23.3 mm, f/4.16 to 4.14. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d12, d16, d22, d30
    1: (11.3, 4.16, 62.42, 36.55, 4.41, 0.65, 38.827226),
    2: (18.0, 4.15, 50.24, 11.51, 3.62, 1.62, 51.446414),
    3: (23.3, 4.14, 42.87, 2.0, 3.0, 2.28, 61.399808),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 7.88342e-06, -8.06096e-09, 7.93046e-12, -4.23301e-15, 1.01688e-18, 0.0),
    4: (-0.899792, 2.3697e-06, -2.99695e-08, 3.31121e-11, -9.56668e-14, 1.00875e-16, 0.0),
    6: (-1.27164, 2.17641e-05, -1.16704e-09, 2.38004e-10, -1.13731e-12, 2.73008e-15, -7.14368e-20),
    30: (2.15251, 1.73997e-05, 2.42187e-08, 1.49596e-10, 7.48665e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d12, d16, d22, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (154.958, 3.5, (1.7725, 49.6)),  # 1
        (29.515, 13.26, None),
        (59.691, 3.5, (1.4971, 81.6)),
        (21.978, 6.87, None),
        (104.438, 2.8, (1.854, 40.4)),  # 5
        (33.401, 9.18, None),
        (-52.053, 2.0, (1.59522, 67.7)),
        (58.197, 2.63, None),
        (-633.593, 1.7, (1.59522, 67.7)),
        (64.481, 0.15, None),  # 10
        (47.826, 6.91, (1.883, 40.8)),
        (-68.507, d12, None),
        (0.0, 0.5, None),  # 13: stop
        (24.007, 1.0, (1.91082, 35.3)),
        (14.117, 5.6, (1.6398, 34.5)),  # 15
        (291.885, d16, None),
        (45.984, 4.52, (1.53172, 48.8)),
        (-29.858, 0.9, (1.91082, 35.3)),
        (83.23, 0.15, None),
        (31.063, 4.41, (1.59551, 39.2)),  # 20
        (-49.772, 1.0, None),
        (0.0, d22, None),
        (-264.017, 0.9, (1.83481, 42.7)),
        (13.003, 4.68, (1.497, 81.5)),
        (123.013, 0.15, None),  # 25
        (21.41, 5.96, (1.497, 81.5)),
        (-19.958, 0.15, None),
        (-37.618, 0.9, (1.7725, 49.6)),
        (14.568, 6.72, (1.58313, 59.4)),
        (-49.967, d30, None),  # 30
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
