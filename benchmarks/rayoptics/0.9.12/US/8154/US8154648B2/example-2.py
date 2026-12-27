"""US8154648B2/example-2: zoom lens, 8 elements, 4.95 to 23.33 mm, f/2.87 to 6.02. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d4, d12, d14
    1: (4.95, 2.87, 42.145, 15.65, 2.84, 2.8),
    2: (11.19, 4.71, None, 5.19, 9.8, 1.85),
    3: (23.33, 6.02, None, 0.2, 21.06, 2.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 4.99109e-04, -8.94706e-06, 1.00727e-07, -7.91343e-10),
    2: (0.0, 2.6107e-04, -5.93572e-06, 7.91557e-08, -6.87609e-09),
    5: (0.0, -2.51325e-05, -7.06371e-06, 7.37768e-06, 0.0),
    6: (0.0, 9.96217e-04, 2.63226e-06, 1.36408e-05, -4.27886e-10),
    13: (0.0, -5.04802e-04, -1.76423e-04, 1.60553e-05, -2.50741e-07),
    14: (0.0, 5.55538e-04, -1.72511e-04, 1.01417e-05, 4.95291e-09),
    15: (0.0, 1.83506e-03, -2.90323e-04, 1.26326e-05, 0.0),
}  # fmt: skip


def rows(d4, d12, d14):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-29.322, 0.85, (1.85135, 40.1)),  # 1
        (7.203, 1.71, None),
        (11.177, 1.68, (2.00178, 19.3)),
        (25.65, d4, None),
        (5.019, 1.85, (1.58313, 59.38)),  # 5
        (26.956, 0.1, None),
        (8.399, 1.52, (1.883, 40.76)),
        (32.055, 0.6, (1.84666, 23.78)),
        (4.17, 0.6, None),
        (9.972, 1.13, (1.65412, 39.68)),  # 10
        (-63.359, 0.3, None),
        (0.0, d12, None),  # 12: stop
        (-15.933, 1.89, (1.55332, 71.68)),
        (-6.47, d14, None),
        (-7.637, 0.85, (1.5254, 56.25)),  # 15
        (-15.47, 0.3, None),
        (0.0, 0.3, (1.51633, 64.14)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 16, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[15:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
