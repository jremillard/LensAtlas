"""US8351130B2/embodiment-2: zoom lens, 10 elements, 5.15 to 25.4 mm, f/2.77 to 3.94. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d4, d10, d11, d18, d20, d22
    1: (5.15, 2.77, 34.1, 0.7, 28.44, 10.47, 3.94, 2.81, 7.56),
    2: (12.83, 4.02, 16.81, 10.8, 15.02, 2.86, 3.29, 5.45, 14.66),
    3: (99.99, 6.0, 2.22, 44.79, 2.06, 1.74, 9.9, 17.09, 10.05),
    4: (6.63, 3.19, 30.31, 2.1, 24.63, 6.53, 4.2, 3.99, 8.39),
    5: (25.4, 3.94, 8.67, 25.99, 5.67, 6.21, 2.21, 8.03, 19.97),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (-0.266095, -9.22048e-07, -1.26585e-09, 2.1217e-12),
    4: (-1.52648, 2.13694e-06, -9.50786e-10, 2.70734e-12),
    12: (-1.65289, 1.6798e-04, -7.48837e-08, 1.02683e-08),
    13: (-121.619, 9.5163e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d10, d11, d18, d20, d22):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (69.679, 1.3, (1.8061, 33.3)),  # 1
        (40.231, 0.2, None),
        (28.101, 5.0, (1.497, 81.5)),
        (-86.856, d4, None),
        (189.77, 1.0, (1.883, 40.8)),  # 5
        (8.053, 3.6, None),
        (-27.748, 0.7, (1.83481, 42.7)),
        (55.972, 0.2, None),
        (17.318, 2.0, (1.94595, 18)),
        (111.345, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (9.189, 3.0, (1.58313, 59.4)),
        (-194.351, 1.93, None),
        (21.684, 0.7, (1.84666, 23.9)),
        (9.089, 0.8, None),  # 15
        (25.828, 2.0, (1.48749, 70.2)),
        (-15.243, 0.3, None),
        (0.0, d18, None),
        (-47.772, 1.0, (1.48749, 70.2)),
        (24.121, d20, None),  # 20
        (18.098, 2.0, (1.48749, 70.2)),
        (-132.406, d22, None),
        (0.0, 1.0, (1.51633, 64.1)),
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
    # From surface 22, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[21:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
