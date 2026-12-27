"""US9154705B2/example-2: zoom lens, 17 elements, 4.76 to 95.56 mm, f/3.47 to 5.86. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d14, d23, d27, d29
    1: (4.76, 3.47, 41.33, 0.8, 41.54, 3.24, 3.18, 5.14),
    2: (35.08, 5.45, None, 40.66, 12.82, 16.81, 5.97, 3.45),
    3: (261.83, 6.62, None, 68.06, 1.6, 12.54, 19.18, 1.87),
    4: (12.88, 4.13, None, 21.28, 23.63, 7.76, 6.87, 4.42),
    5: (95.56, 5.86, None, 58.61, 8.67, 18.49, 9.32, 1.5),
}

ASPHERES = {  # surface: K, A4, A6, A8
    9: (0.0, -1.09097e-04, 7.86217e-07, 2.15451e-09),
    10: (0.0, -1.20797e-04, 1.2179e-06, 0.0),
    16: (0.0, -1.29078e-04, -1.0134e-06, -1.75648e-08),
    17: (0.0, 6.43404e-05, -7.1372e-07, 0.0),
    28: (0.0, 1.19109e-04, -8.59233e-06, 3.12339e-07),
    29: (0.0, 4.20533e-04, -1.45565e-05, 4.31599e-07),
}  # fmt: skip


def rows(d6, d14, d23, d27, d29):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (120.03, 1.4, (1.83481, 42.73)),  # 1
        (46.666, 0.01, (1.56384, 60.67)),
        (46.666, 6.65, (1.497, 81.54)),
        (-307.607, 0.25, None),
        (44.247, 5.5, (1.497, 81.54)),  # 5
        (358.534, d6, None),
        (128.536, 0.8, (1.883, 40.76)),
        (9.812, 5.06, None),
        (-19.316, 0.9, (1.74156, 49.21)),
        (101.738, 0.15, None),  # 10
        (35.558, 2.77, (1.92286, 18.9)),
        (-35.558, 0.01, (1.56384, 60.67)),
        (-35.558, 0.75, (1.83481, 42.73)),
        (0.0, d14, None),
        (0.0, 0.3, None),  # 15: stop
        (9.143, 3.06, (1.58233, 59.3)),
        (-31.376, 0.68, None),
        (11.5, 1.91, (1.53996, 59.46)),
        (77.038, 0.01, (1.56384, 60.67)),
        (77.038, 0.65, (1.90366, 31.32)),  # 20
        (7.149, 1.5, None),
        (14.756, 1.96, (1.497, 81.54)),
        (-3571.103, d23, None),
        (0.0, 1.4, (1.63493, 23.9)),
        (-141.1, 0.37, None),  # 25
        (-31.228, 0.85, (1.53071, 55.69)),
        (13.938, d27, None),
        (17.5, 2.9, (1.53071, 55.69)),
        (-15.547, d29, None),
        (0.0, 0.3, (1.51633, 64.14)),  # 30
        (0.0, 0.53, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
