"""US7599125B2/example-4: zoom lens, 10 elements, 5.08 to 17.7 mm, f/3.57 to 5.09. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d12, d19, d21
    1: (5.08, 3.57, 41.135, 0.6, 9.05, 7.75, 2.76, 2.85),
    2: (9.37, 3.98, None, 5.62, 4.05, 5.16, 5.36, 2.83),
    3: (17.7, 5.09, None, 9.06, 0.6, 1.0, 9.28, 3.07),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 3.30509e-06, -5.05697e-06, 3.19905e-07, -7.90084e-09),
    6: (0.0, 6.4677e-05, -3.26766e-06, 2.27854e-07, -5.97274e-09),
    7: (0.0, -2.04372e-04, 2.19114e-05, -6.67656e-08, -1.55429e-08),
    8: (0.0, -3.1425e-04, 2.31616e-05, 4.37604e-07, -3.72953e-08),
    13: (0.0, -2.87575e-04, -1.45256e-05, 1.95189e-06, -6.50435e-08),
    14: (0.0, 3.80915e-04, -1.07738e-05, 1.66012e-06, -4.60116e-08),
    21: (0.0, 3.9878e-05, -2.7656e-05, 1.66259e-06, -3.70991e-08),
}  # fmt: skip


def rows(d6, d11, d12, d19, d21):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-14705.084, 0.7, (2.00069, 25.46)),  # 1
        (10.212, 2.21, None),
        (0.0, 8.0, (1.84666, 23.78)),
        (0.0, 0.2, None),
        (27.929, 2.69, (1.76802, 49.24)),  # 5
        (-12.555, d6, None),
        (-14.917, 0.7, (1.8061, 40.92)),
        (218.645, 0.4, None),
        (-35.642, 1.91, (1.92286, 20.88)),
        (-9.232, 0.6, (1.883, 40.76)),  # 10
        (433.819, d11, None),
        (0.0, d12, None),  # 12: stop
        (7.465, 2.28, (1.497, 81.54)),
        (-28.835, 0.2, None),
        (23.174, 3.27, (1.497, 81.54)),  # 15
        (-13.702, 0.25, None),
        (7.052, 2.3, (1.48749, 70.23)),
        (-44.558, 0.55, (2.0033, 28.27)),
        (4.23, d19, None),
        (14.974, 2.12, (1.52542, 55.78)),  # 20
        (-22.702, d21, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 25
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
