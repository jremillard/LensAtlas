"""US8411378B2/example-2: zoom lens, 10 elements, 6.06 to 23.5 mm, f/1.85 to 3.77. RayOptics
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
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d13, d16
    1: (6.06, 1.85, 39.715, 32.23, 5.57, 3.61),
    2: (8.51, 2.06, None, 19.19, 7.89, 4.53),
    3: (11.9, 2.4, None, 10.76, 12.61, 5.05),
    4: (16.72, 2.79, None, 3.45, 17.87, 7.44),
    5: (23.5, 3.77, None, 2.04, 32.16, 3.5),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 6.37238e-05, -6.54835e-07, 4.03157e-09, -1.09254e-11),
    2: (-0.946, 5.66356e-05, -2.14616e-07, 0.0, 0.0),
    6: (-1.084, -1.19254e-05, -5.23897e-07, 0.0, 0.0),
    7: (0.0, 1.80444e-06, -4.52219e-07, 0.0, 0.0),
    13: (0.0, 2.49051e-05, -8.13475e-07, 0.0, 0.0),
    17: (0.0, -9.38811e-05, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d4, d13, d16):
    """Surfaces 1 to 22: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-153.38, 1.2, (1.85135, 40.1)),  # 1
        (10.688, 6.2, None),
        (25.676, 1.97, (1.94595, 17.98)),
        (65.236, d4, None),
        (0.0, 0.34, None),  # 5: stop
        (19.232, 2.01, (1.7432, 49.34)),
        (-143.531, 0.1, None),
        (7.995, 2.6, (1.816, 46.62)),
        (13.368, 0.86, (1.80518, 25.42)),
        (5.94, 1.98, None),  # 10
        (-500.0, 0.7, (1.72151, 29.23)),
        (13.109, 2.5, (1.51633, 64.14)),
        (-18.855, d13, None),
        (27.081, 2.9, (1.72916, 54.68)),
        (-22.521, 0.7, (1.7552, 27.51)),  # 15
        (-85.481, d16, None),
        (42.501, 1.5, (1.58313, 59.38)),
        (5293.592, 1.0, None),
        (0.0, 0.5, (1.54771, 62.84)),
        (0.0, 0.5, None),  # 20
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 18, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[17:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
