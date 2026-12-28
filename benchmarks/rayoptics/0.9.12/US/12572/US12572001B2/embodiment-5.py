"""US12572001B2/embodiment-5: zoom lens, 12 elements, 15.53 to 29.15 mm, f/4.6 to 5.59. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d8, d17, d19, d21, d23
    1: (15.53, 4.6, 49.2, 32.68, 4.32, 10.14, 2.4, 15.7),
    2: (20.47, 5.01, 43.44, 17.17, 4.5, 6.17, 2.92, 23.59),
    3: (29.15, 5.59, 35.66, 1.2, 5.63, 3.93, 9.77, 24.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, 7.78121e-06, -1.41841e-07, 1.32693e-09, -7.58503e-12),
    21: (0.0, 4.9377e-05, -4.36212e-08, 1.50692e-09, -6.87281e-12),
}  # fmt: skip


def rows(d8, d17, d19, d21, d23):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.254, 1.8, (2.0509, 26.9)),  # 1
        (19.398, 6.82, None),
        (135.195, 1.4, (1.95375, 32.3)),
        (30.089, 5.41, None),
        (-47.967, 1.3, (1.497, 81.5)),  # 5
        (37.077, 0.19, None),
        (35.891, 7.61, (1.82283, 30.8)),
        (-62.958, d8, None),
        (100.0, 1.0, (1.53458, 47.9)),
        (20.0, 2.47, (1.84733, 42.8)),  # 10
        (-7293.532, 3.2, None),
        (0.0, 6.7, None),  # 12: stop
        (20.31, 3.45, (1.56657, 68.8)),
        (-23.439, 0.77, None),
        (-17.148, 1.0, (1.90043, 37.4)),  # 15
        (58.384, 4.41, (1.497, 81.5)),
        (-15.093, d17, None),
        (-22.042, 1.1, (1.85, 35)),
        (-73.968, d19, None),
        (123.352, 4.61, (1.5138, 54.6)),  # 20
        (-32.035, d21, None),
        (-43.536, 1.5, (1.88449, 39)),
        (-87.118, d23, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
