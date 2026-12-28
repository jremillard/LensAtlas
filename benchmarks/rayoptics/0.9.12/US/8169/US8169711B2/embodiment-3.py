"""US8169711B2/embodiment-3: zoom lens, 12 elements, 4.39 to 68.05 mm, f/2.87 to 5.21. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15, d22, d24, d28
    1: (4.39, 2.87, 38.47, 0.7, 28.06, 14.55, 5.61, 3.0, 0.994072),
    2: (13.56, 3.97, 15.95, 23.36, 14.45, 1.81, 4.75, 12.14, 1.000928),
    3: (126.0, 6.0, 1.76, 70.5, 1.54, 1.76, 34.5, 1.45, 0.98369),
    4: (5.78, 3.09, 33.82, 5.12, 24.04, 9.74, 6.8, 3.82, 0.994175),
    5: (32.76, 4.79, 6.75, 45.9, 6.85, 1.5, 4.39, 19.82, 0.992739),
    6: (68.05, 5.21, 3.26, 62.08, 2.88, 2.29, 13.57, 17.63, 0.990983),
}

ASPHERES = {  # surface: K, A4, A6, A8
    16: (-2.02238, 1.16754e-04, -3.86292e-07, -2.33352e-09),
    17: (153.505, 2.84066e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d15, d22, d24, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (201.982, 1.7, (1.8061, 33.3)),  # 1
        (55.176, 4.8, (1.497, 81.5)),
        (-400.383, 0.2, None),
        (57.434, 3.6, (1.7725, 49.6)),
        (289.31, d5, None),  # 5
        (45.476, 1.0, (1.883, 40.8)),
        (8.621, 3.0, None),
        (45.507, 0.8, (1.883, 40.8)),
        (15.484, 2.4, None),
        (-31.976, 0.7, (1.883, 40.8)),  # 10
        (-209.188, 0.2, None),
        (20.238, 2.2, (1.94595, 18)),
        (165.651, d13, None),
        (0.0, 0.0, None),  # 14: stop
        (0.0, d15, None),  # 15
        (10.476, 3.0, (1.58313, 59.4)),
        (-109.714, 3.19, None),
        (33.725, 0.7, (1.84666, 23.9)),
        (10.497, 0.5, None),
        (27.571, 2.0, (1.48749, 70.2)),  # 20
        (-19.367, 0.3, None),
        (0.0, d22, None),
        (22.82, 2.0, (1.48749, 70.2)),
        (52.535, d24, None),
        (61.754, 1.5, (1.48749, 70.2)),  # 25
        (234.087, 5.15, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, d28, None),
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
    # From surface 26, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[25:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
