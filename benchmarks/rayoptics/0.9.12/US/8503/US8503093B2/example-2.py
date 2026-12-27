"""US8503093B2/example-2: zoom lens, 6 elements, 3.91 to 18.43 mm, f/2.85 to 7.25. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (3.91, 2.85, 42.24, 11.785, 3.307, 1.512),
    2: (8.49, 4.24, None, 4.318, 7.786, 1.557),
    3: (18.43, 7.25, None, 0.879, 17.646, 1.657),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.9047, -7.31917e-04, -4.48631e-05, 4.7592e-06, -5.79203e-08),
    4: (2.286, -1.14753e-03, -8.71361e-06, 4.45605e-06, -8.73198e-08),
    6: (-4.6643, 9.48677e-04, -2.49585e-05, 0.0, 0.0),
    7: (-2.3464, 0.0, 0.0, 0.0, 0.0),
    12: (-2.517, 3.82584e-04, -4.56444e-05, 1.33199e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (300.1141, 0.6, (1.755, 52.34)),  # 1
        (4.6753, 1.1, None),
        (6.6199, 1.85, (1.6328, 23.35)),
        (13.2374, d4, None),
        (0.0, -0.2, None),  # 5: stop
        (7.0117, 1.25, (1.59201, 67.05)),
        (-12.9927, 0.1, None),
        (3.5408, 1.3, (1.816, 46.63)),
        (14.2745, 0.4, (1.79504, 28.69)),
        (2.3832, d10, None),  # 10
        (1000.0, 1.9, (1.5311, 55.91)),
        (-6.9659, d12, None),
        (0.0, 0.21, (1.5168, 63.88)),
        (0.0, 0.3, None),
        (0.0, 0.5, (1.5168, 63.88)),  # 15
        (0.0, 0.6, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
