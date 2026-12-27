"""US8908273B2/example-3: zoom lens, 18 elements, 16.48 to 33.95 mm, f/2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d9, d12, d14, d22, d31
    1: (16.48, 2.884, 54.0, 26.94, 4.95, 3.17, 12.5, 38.46339),
    2: (24.0, 2.884, None, 11.02, 5.4, 6.96, 5.73, 48.801468),
    3: (33.95, 2.884, None, 1.61, 5.76, 10.01, 0.15, 63.798148),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, -3.243e-06, 3.427e-09, -2.701e-12, -3.037e-15, 3.682e-18),
    2: (-0.788, 7.194e-06, -2.832e-09, 9.233e-11, 0.0, 0.0),
    7: (-32.468, 9.425e-06, -3.037e-08, 3.487e-11, 0.0, 0.0),
    20: (-0.414, 1.313e-07, 9.955e-10, -9.031e-14, 7.838e-15, 0.0),
    31: (4.145, 1.073e-05, 8.287e-09, -3.717e-12, 1.076e-13, 4.038e-18),
}  # fmt: skip


def rows(d9, d12, d14, d22, d31):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.973, 3.0, (1.7669, 46.85)),  # 1
        (14.85, 12.6, None),
        (-119.014, 1.55, (1.883, 40.76)),
        (136.109, 2.48, None),
        (-97.824, 1.5, (1.57965, 55.96)),  # 5
        (79.989, 0.2, (1.55389, 38.09)),
        (72.446, 1.0, None),
        (64.497, 5.09, (1.69974, 28.3)),
        (-87.132, d9, None),
        (58.371, 1.05, (1.84666, 23.78)),  # 10
        (26.261, 5.08, (1.61508, 43.13)),
        (-102.896, d12, None),
        (45.706, 4.82, (1.5545, 50.9)),
        (-86.359, d14, None),
        (0.0, 1.71, None),  # 15: stop
        (-104.348, 2.45, (1.83374, 24.06)),
        (-35.279, 1.0, (1.87668, 36.4)),
        (49.535, 4.55, None),
        (-28.181, 0.8, (1.883, 40.76)),
        (-73.586, 0.15, None),  # 20
        (142.004, 4.14, (1.84666, 23.78)),
        (-52.132, d22, None),
        (32.791, 8.24, (1.49782, 82.51)),
        (-35.532, 1.1, (1.84809, 41.65)),
        (1291.165, 0.05, None),  # 25
        (50.902, 6.05, (1.49782, 82.51)),
        (-55.654, 0.15, None),
        (48.297, 1.1, (1.883, 40.76)),
        (20.801, 11.8, (1.49782, 82.51)),
        (-41.073, 1.6, (1.883, 40.76)),  # 30
        (-102.841, d31, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
