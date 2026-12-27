"""US10809505B2/example-8: zoom lens, 8 elements, 3.43 to 13.72 mm, f/2.86 to 4.55. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (3.43, 2.86, 58.35, 23.62, 2.4, 3.8),
    2: (6.86, 3.83, None, 10.01, 5.05, 6.87),
    3: (13.72, 4.55, None, 1.5, 17.21, 3.8),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 4.35939e-04, -7.45935e-06, 4.4285e-08, 0.0),
    4: (0.0, 1.70613e-04, -2.51674e-06, -2.21655e-07, 2.75944e-09),
    8: (0.0, -1.32021e-04, 7.14849e-07, 0.0, 0.0),
    9: (0.0, 1.52985e-04, 1.41879e-06, 0.0, 0.0),
    13: (0.0, -2.25996e-03, 6.34913e-05, 0.0, 0.0),
    14: (0.0, -2.72435e-03, 5.56598e-05, 0.0, 0.0),
    15: (0.0, 7.7435e-04, -2.83005e-06, 0.0, 0.0),
    16: (0.0, 1.66781e-03, -1.33649e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (23.542, 1.4, (1.8515, 40.78)),  # 1
        (10.0, 6.46, None),
        (-25.27, 1.4, (1.58313, 59.38)),
        (8.7, 3.48, None),
        (17.547, 1.86, (1.92286, 18.9)),  # 5
        (38.166, d6, None),
        (0.0, 0.5, None),  # 7: stop
        (8.002, 2.81, (1.7432, 49.34)),
        (-64.968, 1.51, None),
        (53.322, 0.85, (1.90366, 31.32)),  # 10
        (5.167, 2.5, (1.497, 81.61)),
        (-13.919, d12, None),
        (10.225, 0.85, (1.53071, 55.69)),
        (6.02, d14, None),
        (10.679, 2.19, (1.53071, 55.69)),  # 15
        (-48.044, 1.5, None),
        (0.0, 1.3, (1.51633, 64.14)),
        (0.0, 0.51, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.53, None),  # 20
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
