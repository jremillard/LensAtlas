"""US8184388B2/example-5: zoom lens, 10 elements, 6.558 to 19.133 mm, f/3.55 to 4.4. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d6, d11, d14, d20
    1: (6.5581, 3.55, 31.44905, 0.65, 9.78494, 5.01853, 8.32001),
    2: (11.1269, 3.9214, None, 5.64938, 4.7927, 2.95736, 10.3811),
    3: (19.133, 4.4003, None, 9.95713, 0.47, 0.86209, 12.47654),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (0.0, -9.1918e-05, -1.045e-07, 0.0),
    19: (0.0, -3.1583e-05, 2.1705e-06, 0.0),
    20: (0.0, 1.74e-03, 3.47e-05, 2.8e-06),
}  # fmt: skip


def rows(d6, d11, d14, d20):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.1815, 0.6, (1.84666, 23.78)),  # 1
        (8.4567, 2.21, None),
        (0.0, 8.8, (1.90366, 31.32)),
        (0.0, 0.25, None),
        (19.9143, 1.7, (1.71999, 50.23)),  # 5
        (-18.2418, d6, None),
        (-25.3495, 0.54, (1.7725, 49.6)),
        (14.0525, 0.52, None),
        (-1566.4118, 0.52, (1.71999, 50.23)),
        (7.124, 1.2, (1.84666, 23.78)),  # 10
        (25.6235, d11, None),
        (0.0, 0.5, None),  # 12: stop
        (10.2144, 1.35, (1.58913, 61.14)),
        (35.516, d14, None),
        (6.2851, 2.8291, (1.6935, 53.21)),  # 15
        (16.5815, 0.759, (1.63387, 23.38)),
        (100.0, 0.68, (1.92286, 20.88)),
        (5.9861, 0.35, None),
        (6.0036, 2.0, (1.52542, 55.78)),
        (151.7724, d20, None),  # 20
        (0.0, 0.42, (1.55, 67)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    # From surface 20, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[19:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
