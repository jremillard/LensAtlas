"""US10095010B2/embodiment-9: zoom lens, 18 elements, 10.5 to 136.46 mm, f/2.85 to 4.6. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d15, d16, d25, d28
    1: (10.5, 2.85, 31.56, 1.24, 2.77, 34.47, 9.44, 6.35, 12.74),
    2: (47.86, 4.1, 8.8, 23.93, 0.8, 13.75, 3.07, 16.74, 8.72),
    3: (136.46, 4.6, 3.11, 33.66, 3.14, 1.69, 1.23, 12.42, 14.88),
}

ASPHERES = {  # surface: K, A4, A6, A8
    10: (0.0, 2.36968e-05, -4.19034e-07, 4.06008e-09),
    11: (0.0, -2.62604e-05, -6.46769e-07, 6.92358e-09),
    17: (0.0, -1.13595e-05, -4.28085e-08, 5.82192e-11),
    18: (0.0, 1.55704e-05, -5.05319e-08, 2.39408e-10),
}  # fmt: skip


def rows(d7, d9, d15, d16, d25, d28):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (136.108, 1.73, (1.9165, 31.6)),  # 1
        (42.051, 8.04, (1.43875, 94.9)),
        (-319.896, 0.15, None),
        (72.152, 3.26, (1.43875, 94.9)),
        (416.653, 0.13, None),  # 5
        (43.712, 5.02, (1.76385, 48.5)),
        (1640.852, d7, None),
        (-119.7, 0.86, (2.0033, 28.3)),
        (24.879, d9, None),
        (-36.307, 0.95, (1.58313, 59.4)),  # 10
        (15.028, 3.87, None),
        (-21.246, 0.8, (1.43875, 94.9)),
        (283.648, 0.94, None),
        (61.369, 2.07, (1.92286, 18.9)),
        (-59.358, d15, None),  # 15
        (0.0, d16, None),  # 16: stop
        (17.04, 4.81, (1.58313, 59.4)),
        (-259.082, 3.68, None),
        (-930.72, 0.7, (1.834, 37.2)),
        (19.555, 0.46, None),  # 20
        (27.336, 3.33, (1.43875, 94.9)),
        (-29.161, 0.8, None),
        (20.401, 0.58, (1.95375, 32.3)),
        (14.589, 3.38, (1.48749, 70.2)),
        (-92.685, d25, None),  # 25
        (-101.76, 2.7, (1.84666, 23.8)),
        (-12.555, 0.58, (1.7859, 44.2)),
        (24.211, d28, None),
        (33.495, 6.04, (1.48749, 70.2)),
        (-14.418, 0.77, (2.00069, 25.5)),  # 30
        (-41.798, 0.17, None),
        (40.341, 4.48, (1.48749, 70.2)),
        (-25.641, 7.99, None),
        (0.0, 1.45, (1.51633, 64.1)),
        (0.0, 6.89, None),  # 35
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
    # From surface 33, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[32:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
