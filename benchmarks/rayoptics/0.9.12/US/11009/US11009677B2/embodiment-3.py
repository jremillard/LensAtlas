"""US11009677B2/embodiment-3: zoom lens, 13 elements, 5.39 to 118.08 mm, f/1.65 to 3.71. RayOptics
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
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d14, d21, d23
    1: (5.39, 1.65, 36.59, 0.6, 31.46, 8.27, 2.55, 2.36),
    2: (41.05, 3.3, 5.57, 25.13, 6.93, 2.81, 7.46, 2.91),
    3: (118.08, 3.71, 1.94, 31.26, 0.8, 0.6, 2.58, 10.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.03703, 4.08778e-05, -1.4938e-07, 3.24448e-09, -1.82767e-11),
    16: (0.0, -1.67961e-05, 4.5443e-08, 0.0, 0.0),
    20: (-1.09911, 1.41145e-04, 7.99012e-06, -3.88867e-07, 1.57087e-08),
    21: (133.69, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d14, d21, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (66.469, 1.5, (1.85478, 24.8)),  # 1
        (31.563, 6.91, (1.497, 81.5)),
        (-1654.341, 0.15, None),
        (33.328, 4.31, (1.83481, 42.7)),
        (139.064, d5, None),  # 5
        (89.405, 0.9, (1.83481, 42.7)),
        (8.776, 5.21, None),
        (-103.937, 0.7, (1.83481, 42.7)),
        (89.28, 1.25, None),
        (-29.816, 0.65, (1.7725, 49.6)),  # 10
        (37.142, 0.15, None),
        (22.484, 1.99, (1.95906, 17.5)),
        (-20066.46, d13, None),
        (0.0, d14, None),  # 14: stop
        (10.946, 4.48, (1.58313, 59.4)),  # 15
        (112.417, 5.32, None),
        (11.308, 0.6, (1.85478, 24.8)),
        (6.13, 3.4, (1.48749, 70.2)),
        (10.769, 2.34, None),
        (7.228, 2.35, (1.4971, 81.6)),  # 20
        (56.506, d21, None),
        (-74.314, 0.5, (1.834, 37.2)),
        (10.75, d23, None),
        (14.881, 2.72, (1.64769, 33.8)),
        (-23.826, 2.31, None),  # 25
        (0.0, 1.72, (1.51633, 64.1)),
        (0.0, 2.0, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
