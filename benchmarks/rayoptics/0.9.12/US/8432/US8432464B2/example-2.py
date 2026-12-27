"""US8432464B2/example-2: zoom lens, 13 elements, 5.13 to 49.01 mm, f/3.89 to 6.81. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d16, d19
    1: (5.13, 3.89, 40.72, 1.0, 15.05, 6.98, 4.2),
    2: (15.62, 5.69, None, 9.5, 6.54, 3.23, 8.11),
    3: (49.01, 6.81, None, 15.56, 0.5, 2.6, 8.56),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, 5.06395e-06, 7.51622e-08, 1.38532e-09, -6.90374e-12),
    6: (0.0, -6.23781e-06, -3.50013e-08, 1.35599e-09, -1.27928e-24),
    7: (0.0, -2.62339e-05, -1.8364e-07, 1.11207e-13, 7.84124e-26),
    9: (-0.059, 7.5013e-04, 1.44278e-05, -5.98152e-07, -9.09258e-26),
    10: (0.0, -2.11408e-04, 2.12777e-05, -3.47033e-07, -3.6835e-25),
    14: (1.852, -3.47949e-04, -7.39738e-06, 1.51684e-07, 1.93639e-26),
    15: (2.759, 6.04137e-05, -4.24405e-06, 3.64538e-07, 2.56493e-26),
    17: (-2.277, -1.63104e-04, 1.89728e-07, 3.17801e-07, -5.84793e-25),
}  # fmt: skip


def rows(d8, d13, d16, d19):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (85.127, 0.5, (2.00069, 25.46)),  # 1
        (14.313, 2.6, None),
        (0.0, 12.0, (1.90366, 31.32)),
        (0.0, 0.21, None),
        (-225.691, 1.59, (1.7432, 49.34)),  # 5
        (-21.762, 0.2, None),
        (14.439, 2.9, (1.497, 81.54)),
        (-44.212, d8, None),
        (-8.11, 0.3, (1.902, 25.1)),
        (9.442, 0.5, None),  # 10
        (13.99, 2.16, (1.94595, 17.98)),
        (-7.826, 0.3, (1.883, 40.76)),
        (14.833, d13, None),
        (10.087, 1.6, (1.61881, 63.85)),
        (-62.72, 0.2, None),  # 15
        (0.0, d16, None),  # 16: stop
        (15.018, 3.03, (1.497, 81.54)),
        (-5.518, 0.3, (1.85026, 32.27)),
        (-8.771, d19, None),
        (-90.962, 0.3, (2.00069, 25.46)),  # 20
        (4.387, 2.74, (1.51633, 64.14)),
        (55.476, 5.55, None),
        (27.971, 0.3, (1.788, 47.37)),
        (13.293, 2.45, (2.00178, 19.32)),
        (-21.675, 0.2, None),  # 25
        (0.0, 0.5, (1.5488, 67)),
        (0.0, 0.5, None),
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
    # From surface 25, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[24:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
