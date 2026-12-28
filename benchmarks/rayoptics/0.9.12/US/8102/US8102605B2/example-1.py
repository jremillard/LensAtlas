"""US8102605B2/example-1: zoom lens, 11 elements, 5.31 to 25.47 mm, f/2.88 to 5.14. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d11, d20, d22
    1: (5.31, 2.88, 41.22, 0.3, 15.98, 0.84, 7.83),
    2: (11.01, 3.8, 22.89, 5.25, 5.88, 2.76, 11.82),
    3: (25.47, 5.14, 10.34, 16.24, 2.79, 16.61, 10.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (1.67568, -6.1532e-04, -1.43803e-05, -1.12883e-06),
    14: (8.33449, 4.65523e-05, -1.10901e-05, -7.15697e-07),
}  # fmt: skip


def rows(d3, d11, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.97, 1.2, (2.14352, 17.8)),  # 1
        (19.412, 3.98, (1.7725, 49.6)),
        (66.573, d3, None),
        (33.962, 0.95, (1.883, 40.8)),
        (7.406, 3.3, None),  # 5
        (42.34, 0.9, (1.883, 40.8)),
        (10.414, 2.7, None),
        (-32.227, 0.8, (1.804, 46.6)),
        (267.592, 0.2, None),
        (18.171, 1.8, (1.94595, 18)),  # 10
        (229.649, d11, None),
        (0.0, 0.8, None),  # 12: stop
        (9.011, 2.2, (1.57135, 53)),
        (-23.535, 0.2, None),
        (8.05, 2.4, (1.48749, 70.2)),  # 15
        (34.497, 0.7, (2.00069, 25.5)),
        (6.391, 1.46, None),
        (-23.58, 1.2, (1.48749, 70.2)),
        (-8.935, 0.5, None),
        (0.0, d20, None),  # 20
        (13.392, 2.0, (1.48749, 70.2)),
        (109.205, d22, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 1.2, None),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
