"""US7656590B2/example-6: zoom lens, 7 elements, 8.08 to 23.26 mm, f/2.87 to 5.61. RayOptics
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
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d9, d11, d13
    1: (8.08, 2.87, 30.685, 14.0, 1.15, 2.51, 4.48),
    2: (10.34, 3.32, 23.91, 10.62, 4.22, 2.2, 3.74),
    3: (13.41, 3.9, 18.49, 7.52, 6.96, 2.46, 3.12),
    4: (17.93, 4.7, 13.97, 4.61, 10.08, 2.98, 2.57),
    5: (23.26, 5.61, 10.895, 2.5, 12.89, 3.95, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (8.816, -4.13122e-04, 2.62067e-05, -5.70488e-07, 4.91698e-09),
    3: (9.676, -7.27584e-04, 2.58033e-05, -5.21907e-07, -1.06649e-09),
    5: (-1.245, 7.19784e-04, -1.53107e-05, 3.19896e-06, 0.0),
    6: (0.0, 5.311e-04, -2.86233e-05, 3.81056e-06, 0.0),
    11: (0.0, 1.07531e-04, -9.60733e-07, -7.21707e-07, 1.57456e-08),
    13: (-0.56, 2.26496e-04, -1.07789e-05, 4.12967e-07, -3.58833e-09),
}  # fmt: skip


def rows(d3, d9, d11, d13):
    """Surfaces 1 to 17: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-33.739, 0.8, (1.58313, 59.38)),  # 1
        (13.645, 0.67, (1.63494, 23.22)),
        (19.343, d3, None),
        (0.0, 0.0, None),  # 4: stop
        (5.01, 1.44, (1.83481, 42.71)),  # 5
        (-69.498, 0.15, None),
        (11.772, 1.1, (1.83481, 42.71)),
        (-614.613, 0.5, (1.80518, 25.42)),
        (3.408, d9, None),
        (212.094, 0.8, (1.52542, 55.78)),  # 10
        (24.454, d11, None),
        (103.939, 2.11, (1.7432, 49.34)),
        (-10.38, d13, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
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
    # From surface 13, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[12:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
