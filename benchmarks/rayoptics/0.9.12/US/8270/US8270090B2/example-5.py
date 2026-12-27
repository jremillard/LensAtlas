"""US8270090B2/example-5: zoom lens, 12 elements, 5.06 to 17.42 mm, f/3.53 to 5.05. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d12, d15, d18
    1: (5.06, 3.53, 40.39, 0.6, 9.64, 6.52, 1.51),
    2: (9.4, 4.36, None, 6.19, 4.05, 4.49, 3.54),
    3: (17.42, 5.05, None, 9.73, 0.5, 2.05, 5.99),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.12745e-04, 1.63754e-06, -7.60798e-08, 2.26275e-09),
    6: (0.0, 2.64442e-04, -4.25493e-06, 0.0, 0.0),
    7: (0.0, -1.66605e-05, 7.56969e-07, -4.90942e-08, 1.9041e-09),
    13: (0.0, -1.63972e-04, -8.11604e-05, 1.51106e-05, -8.36047e-07),
    14: (0.0, 9.51043e-05, -9.47965e-05, 1.78131e-05, -1.00149e-06),
    16: (0.0, -3.56969e-04, -1.93641e-05, 2.58109e-06, -1.18322e-07),
}  # fmt: skip


def rows(d7, d12, d15, d18):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (47.576, 0.8, (2.00069, 25.46)),  # 1
        (9.865, 2.12, None),
        (0.0, 8.1, (2.00069, 25.46)),
        (0.0, 0.2, None),
        (14.509, 0.5, (1.68893, 31.16)),  # 5
        (16.229, 2.7, (1.76802, 49.24)),
        (-22.201, d7, None),
        (57.0, 0.5, (1.883, 40.76)),
        (6.9, 1.04, None),
        (-13.215, 0.45, (1.883, 40.76)),  # 10
        (8.234, 1.13, (1.92286, 20.88)),
        (-9043.884, d12, None),
        (9.884, 1.51, (1.62299, 58.12)),
        (-31.235, 1.0, None),
        (0.0, d15, None),  # 15: stop
        (9.047, 2.39, (1.62299, 58.12)),
        (-7.416, 0.54, (1.92286, 20.88)),
        (-11.778, d18, None),
        (-67.084, 0.5, (2.0033, 28.27)),
        (4.329, 2.38, (1.51633, 64.14)),  # 20
        (12.252, 0.99, None),
        (13.483, 1.79, (1.84666, 23.78)),
        (-405.338, 4.51, None),
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.5, None),  # 25
        (0.0, 0.5, (1.5168, 64.2)),
        (0.0, 0.37, None),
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
