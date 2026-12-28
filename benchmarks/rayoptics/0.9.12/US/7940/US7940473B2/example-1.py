"""US7940473B2/example-1: zoom lens, 12 elements, 5.16 to 80.75 mm, f/1.65 to 3.3. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d5, d13, d20, d23, d28
    1: (5.16, 1.65, 30.17, 0.711, 26.83, 6.356, 6.6, 1.371765),
    2: (26.09, 2.87, 6.56, 19.448, 8.093, 2.3, 10.655, 1.471069),
    3: (80.75, 3.3, 2.13, 26.031, 1.51, 10.559, 2.397, 1.481899),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    15: (-1.0, 6.56e-05, 2.22e-07, 3.28e-09, -5.66e-12),
    19: (0.341, -1.71e-04, -6.88e-07, -1.13e-08, 0.0),
}  # fmt: skip


def rows(d5, d13, d20, d23, d28):
    """Surfaces 1 to 28: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.155, 1.6, (1.84666, 23.8)),  # 1
        (28.978, 6.15, (1.60311, 60.6)),
        (-396.314, 0.17, None),
        (25.337, 3.5, (1.6968, 55.5)),
        (62.366, d5, None),  # 5
        (62.322, 0.75, (1.883, 40.8)),
        (7.208, 1.739, None),
        (16.946, 0.7, (1.834, 37.2)),
        (10.392, 2.23, None),
        (-19.9, 0.65, (1.72, 50.2)),  # 10
        (59.661, 0.143, None),
        (16.53, 1.75, (1.92286, 18.9)),
        (3370.896, d13, None),
        (0.0, 1.65, None),  # 14: stop
        (11.714, 2.95, (1.6935, 53.2)),  # 15
        (77.864, 2.91, None),
        (84.521, 0.6, (1.84666, 23.8)),
        (16.567, 0.452, None),
        (23.342, 2.5, (1.58313, 59.4)),
        (-100.078, d20, None),  # 20
        (20.982, 3.0, (1.65844, 50.9)),
        (-10.806, 0.6, (1.84666, 23.8)),
        (-25.367, d23, None),
        (0.0, 0.7, (1.514, 70)),
        (0.0, 0.7, (1.51633, 64.1)),  # 25
        (0.0, 2.6, None),
        (0.0, 0.7, (1.5, 60)),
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
    # From surface 23, the last one with power.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(thickness for _, thickness, _ in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
