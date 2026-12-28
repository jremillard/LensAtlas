"""US9494775B2/example-1: zoom lens, 14 elements, 12.85 to 60.77 mm, f/2.06 to 4.2. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d3, d9, d16, d21, d25, d27
    1: (12.85, 2.06, 35.5, 1.05, 22.76, 2.03, 1.92, 3.93, 3.25),
    2: (22.91, 3.5, 24.54, 6.35, 10.72, 2.08, 3.76, 3.97, 8.27),
    3: (60.77, 4.2, 10.49, 17.19, 0.42, 1.3, 9.74, 12.94, 8.29),
}

ASPHERES = {  # surface: K, A4, A6, A8
    11: (0.27394, -3.21257e-05, -2.27136e-08, 0.0),
    12: (0.0, -8.68566e-06, 8.42296e-08, 0.0),
    17: (0.0, -3.81853e-06, 5.53546e-07, 8.7465e-09),
    18: (0.0, 5.86535e-05, 7.68295e-07, 1.04881e-08),
    24: (0.0, 4.42459e-05, 1.40797e-06, -1.95999e-08),
    25: (0.0, 5.16516e-05, 7.56329e-07, -1.18781e-08),
}  # fmt: skip


def rows(d3, d9, d16, d21, d25, d27):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (34.573, 1.1, (1.92286, 18.9)),  # 1
        (27.262, 5.0, (1.7725, 49.6)),
        (212.415, d3, None),
        (688.425, 0.75, (1.91082, 35.3)),
        (12.641, 6.11, None),  # 5
        (-31.8, 0.62, (1.713, 53.9)),
        (43.958, 0.06, None),
        (30.719, 2.26, (1.95906, 17.5)),
        (-2714.007, d9, None),
        (0.0, -0.1, None),  # 10
        (17.866, 3.4, (1.76802, 49.2)),
        (-197.635, 0.34, None),
        (12.234, 3.15, (1.48749, 70.2)),
        (22.683, 0.55, (2.00069, 25.5)),
        (11.111, 4.71, None),  # 15
        (0.0, d16, None),  # 16: stop
        (15.821, 2.03, (1.6935, 53.2)),
        (68.004, 0.8, None),
        (-65.0, 0.65, (1.80518, 25.4)),
        (56.23, 3.05, (1.48749, 70.2)),  # 20
        (-17.207, d21, None),
        (62.045, 1.41, (1.834, 37.2)),
        (248.502, 2.0, None),
        (-18.164, 0.7, (1.85135, 40.1)),
        (61.856, d25, None),  # 25
        (31.261, 3.8, (1.91082, 35.3)),
        (-236.639, d27, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 3.43, None),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 27, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[26:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
