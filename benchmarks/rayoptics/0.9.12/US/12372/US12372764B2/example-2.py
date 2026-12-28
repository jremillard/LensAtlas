"""US12372764B2/example-2: zoom lens, 11 elements, 100 to 350 mm, f/5.77 to 8.24. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d13, d17, d20
    1: (100.0, 5.77, 12.21, 16.89, 41.71, 11.14, 21.0, 53.88),
    2: (187.74, 7.05, 6.57, 59.69, 26.23, 6.27, 12.34, 82.89),
    3: (350.0, 8.24, 3.54, 92.8, 3.6, 4.09, 2.19, 117.84),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    16: (0.0, -3.77585e-05, -1.11836e-07, 2.47802e-10, -1.60309e-12, 7.41207e-15),
    17: (0.0, -3.68964e-05, -1.2756e-07, 4.90571e-10, -3.52309e-12, 1.66624e-14),
}  # fmt: skip


def rows(d5, d8, d13, d17, d20):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (125.719, 4.61, (1.48749, 70.2)),  # 1
        (0.0, 0.15, None),
        (206.094, 1.9, (1.6134, 44.3)),
        (61.613, 5.96, (1.497, 81.5)),
        (3311.719, d5, None),  # 5
        (-94.238, 1.0, (1.7725, 49.6)),
        (29.812, 2.85, (2.0509, 26.9)),
        (59.746, d8, None),
        (0.0, 0.6, None),  # 9: stop
        (33.8, 5.49, (1.48749, 70.2)),  # 10
        (-59.212, 5.76, None),
        (-33.313, 1.3, (2.001, 29.1)),
        (-79.764, d13, None),
        (669.192, 3.5, (1.59282, 68.6)),
        (-38.012, 8.0, None),  # 15
        (31.365, 3.0, (1.5311, 55.9)),
        (27.194, d17, None),
        (190.513, 2.22, (1.95906, 17.5)),
        (-407.02, 0.95, (1.804, 46.5)),
        (42.702, d20, None),  # 20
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
