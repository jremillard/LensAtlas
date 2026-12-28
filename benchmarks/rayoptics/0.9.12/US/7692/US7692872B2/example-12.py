"""US7692872B2/example-12: zoom lens, 9 elements, 5.15 to 48.87 mm, f/3.36 to 5.96. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d14, d16
    1: (5.15, 3.36, 40.73, 0.31, 15.45, 3.78, 4.54),
    2: (8.81, 4.23, 24.255, 3.41, 11.12, 8.22, 4.04),
    3: (15.79, 4.74, 13.795, 8.39, 7.82, 11.82, 4.06),
    4: (28.07, 5.31, 7.93, 12.52, 4.28, 14.78, 5.18),
    5: (48.87, 5.96, 4.605, 16.07, 1.69, 17.43, 3.42),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-3.972, 4.13394e-06, 4.63395e-08, -6.50879e-10, 2.90626e-12),
    4: (-0.111, -6.14674e-05, -3.33679e-07, 2.92803e-08, -2.45626e-10),
    5: (0.413, 3.81035e-05, 2.66968e-06, -4.09971e-07, 1.54581e-09),
    8: (-4.603, -3.96628e-04, -3.58192e-06, 3.21097e-07, -1.28816e-08),
    10: (0.157, -1.15088e-03, -2.04327e-05, -1.90641e-06, 5.82253e-08),
    11: (-0.203, 4.53698e-04, 5.77349e-06, -2.08968e-06, 1.93213e-07),
    15: (0.0, -2.25008e-04, 1.13444e-05, 2.19589e-08, -4.77186e-09),
    16: (0.0, -1.39272e-04, 9.25184e-07, 4.18731e-07, -9.51364e-09),
}  # fmt: skip


def rows(d3, d8, d14, d16):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (22.671, 0.8, (2.0017, 20.64)),  # 1
        (16.396, 3.45, (1.7725, 49.6)),
        (-1488.59, d3, None),
        (1299.471, 0.8, (1.83481, 42.71)),
        (6.672, 2.32, None),  # 5
        (104.804, 2.16, (1.92286, 20.88)),
        (-11.068, 0.8, (1.83481, 42.71)),
        (28.36, d8, None),
        (0.0, 0.3, None),  # 9: stop
        (4.896, 2.31, (1.497, 81.54)),  # 10
        (-14.013, 0.1, None),
        (5.674, 1.29, (1.83215, 52.64)),
        (7.987, 0.49, (2.0033, 28.27)),
        (3.398, d14, None),
        (-181.101, 2.51, (1.7433, 49.33)),  # 15
        (-11.855, d16, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.4, None),  # 20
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
