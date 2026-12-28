"""US7885013B2/example-5: zoom lens, 9 elements, 5.12 to 48.96 mm, f/3.3 to 6.01. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.12, 3.3, 40.26, 0.22, 15.5, 3.49, 3.94),
    2: (8.76, 4.23, 23.7, 3.62, 11.82, 8.39, 3.4),
    3: (15.93, 5.0, 13.365, 8.54, 8.18, 12.35, 3.71),
    4: (28.29, 5.62, 7.675, 13.19, 5.41, 15.18, 3.4),
    5: (48.96, 6.01, 4.51, 16.42, 1.39, 16.8, 3.36),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (0.0, 7.85007e-06, 6.48772e-10, -1.78686e-10, 9.92964e-13),
    4: (9.661, 3.86707e-05, -9.71266e-07, 4.00322e-08, -4.59818e-10),
    5: (0.487, 3.15015e-05, 6.2189e-06, -5.15861e-07, 1.52931e-08),
    8: (-1.686, -3.65583e-04, -2.14376e-06, 9.39262e-08, -8.53029e-09),
    10: (1.266, -1.65072e-03, -5.88005e-05, -5.46088e-06, -2.59951e-07),
    11: (-6.076, 1.19118e-04, 4.57799e-06, -7.41918e-06, 5.32189e-07),
    15: (0.0, 7.57492e-05, -5.18922e-07, 0.0, 0.0),
    16: (0.0, 1.02405e-04, -1.89883e-06, 2.69622e-08, 0.0),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (26.484, 0.8, (1.94595, 17.98)),  # 1
        (19.039, 3.57, (1.76802, 49.24)),
        (-142.037, d3, None),
        (-83.779, 0.8, (1.85135, 40.1)),
        (7.043, 2.45, None),  # 5
        (-209.901, 1.82, (1.94595, 17.98)),
        (-14.409, 0.7, (1.76802, 49.24)),
        (59.068, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (5.492, 2.38, (1.6935, 53.21)),  # 10
        (-18.302, 0.1, None),
        (5.217, 1.46, (1.497, 81.54)),
        (34.074, 0.51, (2.0033, 28.27)),
        (3.421, d14, None),
        (25.754, 2.63, (1.76802, 49.24)),  # 15
        (-16.836, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.37, None),  # 20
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
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
