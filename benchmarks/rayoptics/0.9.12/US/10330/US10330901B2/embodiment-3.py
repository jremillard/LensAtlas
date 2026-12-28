"""US10330901B2/embodiment-3: zoom lens, 13 elements, 4.53 to 35.72 mm, f/1.65 to 5. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d8, d16, d20, d25
    1: (4.53, 1.65, 67.6, 48.38, 2.88, 1.76, 7.96),
    2: (10.06, 2.75, 30.5, 30.33, 5.4, 22.1, 3.13),
    3: (35.72, 5.0, 8.59, 3.27, 21.63, 32.95, 3.13),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    10: (-0.817693, 9.93822e-06, -1.05638e-07, 2.47774e-09, -1.65865e-12),
    11: (0.0, 3.43433e-05, -1.23121e-07, 2.38719e-09, 0.0),
    17: (0.0, -4.60533e-05, 2.55474e-06, -3.99155e-08, 0.0),
    18: (1.38096, -8.97568e-05, 1.90093e-06, -3.42449e-08, 0.0),
}  # fmt: skip


def rows(d8, d16, d20, d25):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.07, 1.9, (1.91082, 35.3)),  # 1
        (18.85, 7.76, None),
        (40.829, 1.2, (1.7725, 49.6)),
        (14.396, 10.26, None),
        (-43.669, 1.0, (1.59522, 67.7)),  # 5
        (46.375, 0.11, None),
        (29.53, 2.16, (1.99692, 16.4)),
        (52.638, d8, None),
        (0.0, 1.0, None),  # 9: stop
        (21.027, 3.93, (1.88202, 37.2)),  # 10
        (-72.219, 1.74, None),
        (32.095, 1.94, (1.59522, 67.7)),
        (-92.409, 0.5, (1.85478, 24.8)),
        (15.628, 1.18, None),
        (24.058, 3.25, (1.497, 81.5)),  # 15
        (-20.558, d16, None),
        (-15.753, 0.5, (1.6935, 53.2)),
        (22.352, 4.25, None),
        (-29.079, 2.54, (1.6968, 55.5)),
        (-13.891, d20, None),  # 20
        (18.294, 3.86, (1.59522, 67.7)),
        (568.155, 0.11, None),
        (51.026, 3.84, (1.59522, 67.7)),
        (-23.614, 0.55, (1.84666, 23.9)),
        (-72.348, d25, None),  # 25
        (0.0, 1.75, (1.51633, 64.1)),
        (0.0, 0.4, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
