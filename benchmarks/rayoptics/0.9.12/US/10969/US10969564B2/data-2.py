"""US10969564B2/data-2: zoom lens, 13 elements, 9.06 to 42.7 mm, f/1.85 to 2.88. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d12, d18, d20, d22, d26
    1: (9.06, 1.85, 35.52, 0.7, 9.67, 6.14, 5.95, 4.27, 2.57, 2.46),
    2: (20.04, 2.54, 20.7, 7.15, 0.46, 5.05, 4.83, 6.88, 4.27, 6.54),
    3: (42.7, 2.88, 10.47, 16.68, 0.45, 0.45, 1.0, 13.39, 7.62, 3.61),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, -4.65934e-06, 4.38122e-08, -6.81216e-09, -2.18082e-11),
    7: (0.0, -9.12074e-06, 1.49732e-07, -5.99692e-09, -8.4947e-11),
    13: (0.0, -4.111e-05, 1.81977e-07, 1.0365e-09, 1.88368e-11),
    14: (0.0, 2.16197e-05, 7.33267e-08, 3.42534e-09, 0.0),
    21: (0.0, -2.60024e-05, -2.2212e-07, 4.76418e-10, -1.80435e-11),
    25: (0.0, -4.90844e-05, 2.8181e-07, 1.83805e-10, -8.25789e-12),
}  # fmt: skip


def rows(d3, d11, d12, d18, d20, d22, d26):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (30.71, 0.85, (1.95906, 17.5)),  # 1
        (20.927, 4.38, (1.83481, 42.7)),
        (209.495, d3, None),
        (114.307, 0.6, (1.804, 46.6)),
        (10.031, 3.68, None),  # 5
        (-49.811, 0.5, (1.85135, 40.1)),
        (38.37, 0.05, None),
        (22.886, 1.74, (1.95906, 17.5)),
        (-109.634, 0.82, None),
        (-21.9, 0.4, (1.83481, 42.7)),  # 10
        (0.0, d11, None),
        (0.0, d12, None),  # 12: stop
        (15.517, 2.31, (1.76802, 49.2)),
        (-66.096, 0.1, None),
        (13.213, 2.3, (1.883, 40.8)),  # 15
        (-267.189, 0.4, (1.85478, 24.8)),
        (9.452, 2.22, None),
        (0.0, d18, None),
        (19.414, 2.15, (1.59282, 68.6)),
        (-388.457, d20, None),  # 20
        (36.272, 1.58, (1.55332, 71.7)),
        (-101.493, d22, None),
        (-19.241, 0.5, (1.80518, 25.4)),
        (69.918, 0.05, None),
        (16.052, 2.87, (1.85135, 40.1)),  # 25
        (85.135, d26, None),
        (0.0, 1.2, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
