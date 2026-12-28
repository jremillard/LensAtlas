"""US8498057B2/embodiment-6: zoom lens, 6 elements, 4.7 to 22.7 mm, f/3.6 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12, d16
    1: (4.7, 3.6, 42.5, 16.472, 2.895, 3.626, 0.589897),
    2: (10.3, 5.4, 21.9, 6.028, 10.375, 2.506, 0.590128),
    3: (22.7, 6.0, 10.2, 0.61, 23.184, 1.8, 0.596275),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, -1.84e-04, 2.586e-06, 1.919e-07, -5.208e-09),
    4: (0.0, -4.095e-04, -3.67e-06, 4.065e-07, -1.229e-08),
    9: (2.09, -1.583e-03, -9.607e-05, -8.475e-07, -2.494e-07),
    10: (-0.11, 7.766e-04, 6.135e-05, -1.587e-05, 1.434e-06),
    11: (0.0, 4.522e-04, -3.21e-05, 2.814e-06, -7.709e-08),
    12: (0.0, 9.701e-04, -5.396e-05, 3.894e-06, -9.832e-08),
}  # fmt: skip


def rows(d4, d10, d12, d16):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-147.609, 0.7, (1.72916, 54.7)),  # 1
        (6.732, 1.692, None),
        (12.535, 1.93, (1.6355, 23.9)),
        (37.051, d4, None),
        (0.0, 0.65, None),  # 5: stop
        (6.035, 2.28, (1.883, 40.8)),
        (-19.954, 0.74, (2.00272, 19.3)),
        (64.149, 0.299, None),
        (7.382, 1.0, (1.6355, 23.9)),
        (4.015, d10, None),  # 10
        (146.897, 1.83, (1.54358, 55.7)),
        (-10.149, d12, None),
        (0.0, 0.3, (1.5168, 64.2)),
        (0.0, 0.56, None),
        (0.0, 0.5, (1.5168, 64.2)),  # 15
        (0.0, d16, None),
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
