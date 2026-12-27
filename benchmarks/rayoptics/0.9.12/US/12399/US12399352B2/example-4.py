"""US12399352B2/example-4: zoom lens, 14 elements, 19.72 to 53.16 mm, f/4.12 to 6.07. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d2, d11, d17, d20, d22, d24, d26
    1: (19.72, 4.12, 48.13, 0.67, 24.1, 8.62, 4.53, 5.56, 1.37, 21.4),
    2: (32.07, 5.08, None, 9.96, 10.74, 5.36, 6.06, 7.29, 7.55, 30.38),
    3: (53.16, 6.07, None, 25.28, 0.8, 1.83, 6.02, 10.86, 5.19, 51.52),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (0.0, -1.78711e-06, 1.18552e-08, 0.0, 0.0),
    23: (0.0, -6.82095e-05, 2.64141e-07, -1.97264e-09, 5.95498e-12),
    24: (0.0, -5.99353e-05, 2.04911e-07, -1.2064e-09, 2.99152e-12),
}  # fmt: skip


def rows(d2, d11, d17, d20, d22, d24, d26):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.509, 5.16, (1.60311, 60.6)),  # 1
        (205.096, d2, None),
        (86.022, 1.5, (1.8515, 40.8)),
        (21.448, 2.69, None),
        (38.852, 0.15, (1.56039, 36.6)),  # 5
        (40.313, 1.3, (1.7725, 49.6)),
        (14.601, 7.04, None),
        (-57.247, 1.2, (1.497, 81.6)),
        (24.306, 0.35, None),
        (23.136, 4.33, (1.91082, 35.3)),  # 10
        (310.933, d11, None),
        (75.644, 3.09, (1.59282, 68.6)),
        (-94.391, 3.05, None),
        (0.0, 2.93, None),  # 14: stop
        (73.587, 7.1, (1.55032, 75.5)),  # 15
        (-13.553, 1.3, (1.8042, 46.5)),
        (-26.222, d17, None),
        (62.686, 1.5, (1.8707, 40.7)),
        (17.806, 8.9, (1.5941, 60.5)),
        (-37.108, d20, None),  # 20
        (349.61, 1.2, (1.8707, 40.7)),
        (32.301, d22, None),
        (-797.162, 2.5, (1.5311, 55.9)),
        (910.78, d24, None),
        (1862.912, 5.35, (1.51742, 52.2)),  # 25
        (-36.134, d26, None),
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
