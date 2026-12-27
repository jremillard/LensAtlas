"""US10809505B2/example-17: zoom lens, 9 elements, 3.53 to 12.35 mm, f/1.65 to 2.51. RayOptics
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
STOP = 7

POSITIONS = {  # focal length, F-number, half field, d6, d14, d16
    1: (3.53, 1.65, 68.055, 28.97, 2.2, 3.71),
    2: (6.6, 1.98, None, 11.94, 5.14, 4.61),
    3: (12.35, 2.51, None, 1.8, 12.55, 3.6),
}

ASPHERES = {  # surface: K, A4, A6, A8
    8: (-0.018, -8.48629e-05, -1.71721e-07, -1.97461e-09),
    9: (0.0, 1.33316e-04, -6.84529e-07, 3.67882e-09),
    15: (0.0, -4.74867e-04, 1.57328e-05, 0.0),
    16: (0.0, -6.73925e-04, 6.95273e-06, 0.0),
    17: (0.0, 1.23354e-03, -3.93936e-05, 0.0),
    18: (0.0, 2.38248e-03, -3.43955e-05, 0.0),
}  # fmt: skip


def rows(d6, d14, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (48.096, 1.2, (1.816, 46.62)),  # 1
        (8.647, 7.43, None),
        (-24.656, 1.0, (1.6516, 58.55)),
        (23.886, 1.5, None),
        (21.753, 2.5, (1.89286, 20.36)),  # 5
        (66.058, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (10.714, 3.49, (1.7432, 49.34)),
        (-33.29, 1.77, None),
        (43.748, 0.8, (2.001, 29.13)),  # 10
        (7.777, 4.36, (1.43875, 94.66)),
        (-16.171, 0.5, None),
        (112.239, 1.4, (1.497, 81.61)),
        (-24.059, d14, None),
        (-48.489, 0.8, (1.53071, 55.69)),  # 15
        (12.93, d16, None),
        (156.323, 1.5, (1.53071, 55.69)),
        (-11.015, 1.5, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),  # 20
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
