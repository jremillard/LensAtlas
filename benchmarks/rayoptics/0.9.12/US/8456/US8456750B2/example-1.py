"""US8456750B2/example-1: zoom lens, 6 elements, 4.066 to 16.287 mm, f/2.89 to 6.58. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d10
    1: (4.066, 2.89, 40.34, 10.235, 4.634),
    2: (8.138, 4.11, 22.19, 3.777, 9.057),
    3: (16.287, 6.58, 11.28, 0.55, 17.907),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (7.376, 1.4185e-05, -8.9566e-05, 2.5963e-06, -4.9331e-07),
    4: (0.0, -6.7661e-04, -9.6376e-06, -1.1201e-05, 4.5821e-07),
    6: (-0.404, -8.2878e-04, 7.8992e-06, -4.2921e-06, 1e-15),
    12: (0.0, 4.1828e-04, -6.7654e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-64.7052, 0.7, (1.755, 52.3)),  # 1
        (4.0284, 1.15, None),
        (10.1654, 1.75, (1.6074, 27)),
        (-78.7392, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.841, 1.6, (1.76802, 49.2)),
        (-6.5341, 0.4, (1.84666, 23.8)),
        (-18.0569, 0.1, None),
        (5.399, 1.0, (1.6074, 27)),
        (2.648, d10, None),  # 10
        (32.1069, 1.55, (1.5311, 56)),
        (-10.9293, 1.422, None),
        (0.0, 0.71, (1.5168, 64.1)),
        (0.0, 0.9, None),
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
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
