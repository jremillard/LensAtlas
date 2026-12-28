"""US9952446B2/example-3: zoom lens, 12 elements, 17.84 to 85.85 mm, f/1.85 to 2.47. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d14, d20, d22
    1: (17.84, 1.85, 9.55, 2.39, 20.41, 4.8, 6.15),
    2: (45.88, 2.09, 3.74, 14.89, 7.91, 7.41, 3.54),
    3: (85.85, 2.47, 2.0, 21.32, 1.48, 1.57, 9.39),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (0.0636561, -4.58066e-05, -6.41225e-08, -1.02282e-09),
    17: (0.0, 4.78853e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d14, d20, d22):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.672, 3.6, (1.48749, 70.2)),  # 1
        (-220.569, 0.15, None),
        (40.056, 4.2, (1.497, 81.5)),
        (178.292, 0.15, None),
        (24.838, 4.5, (1.497, 81.5)),  # 5
        (59.639, 9.32, None),
        (62.096, 1.0, (1.85478, 24.8)),
        (20.292, d8, None),
        (192.113, 0.5, (1.91082, 35.3)),
        (10.909, 2.2, None),  # 10
        (-12.423, 0.5, (1.7725, 49.6)),
        (-87.81, 1.51, None),
        (70.846, 1.2, (1.95906, 17.5)),
        (-42.199, d14, None),
        (0.0, 1.5, None),  # 15: stop
        (12.245, 3.5, (1.6935, 53.2)),
        (-63.237, 2.63, None),
        (18.596, 0.6, (1.85478, 24.8)),
        (6.947, 3.7, (1.48749, 70.2)),
        (-150.996, d20, None),  # 20
        (-85.804, 0.5, (1.48749, 70.2)),
        (14.16, d22, None),
        (15.445, 2.0, (2.001, 29.1)),
        (259.601, 2.0, None),
        (0.0, 2.34, (1.51633, 64.1)),  # 25
        (0.0, 2.81, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
