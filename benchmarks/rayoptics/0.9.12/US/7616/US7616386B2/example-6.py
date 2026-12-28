"""US7616386B2/example-6: zoom lens, 11 elements, 3.5 to 130 mm, f/1.44 to 4.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d18, d21
    1: (3.5003, 1.44, 32.51, 0.65, 24.65644, 13.94613, 6.00607),
    2: (13.6219, 2.18, 9.38, 14.36067, 10.94577, 7.49367, 12.45854),
    3: (129.9995, 4.45, 1.07, 23.1265, 2.17994, 17.25271, 2.6995),
}

ASPHERES = {  # surface: K, A5, A6, ... A13
    15: (-0.87547, -1.50137e-07, 0.0, -9.41021e-08, 0.0, 4.38545e-09, 0.0, -4.74233e-11, 0.0, 4.76488e-14),
    16: (-10.6523, -4.77242e-06, 0.0, 2.5806e-07, 0.0, -2.61728e-09, 0.0, -6.1595e-13, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d13, d18, d21):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (46.17511, 1.45, (2.18, 30)),  # 1
        (24.00867, 5.8, (1.83, 59)),
        (237.51436, 0.15, None),
        (24.05337, 3.5, (1.83, 55.5)),
        (68.08192, d5, None),  # 5
        (24.47196, 0.7, (2.0033, 28.3)),
        (4.62238, 2.65, None),
        (-16.14275, 0.55, (1.882997, 40.8)),
        (36.29418, 0.45, None),
        (9.84248, 2.3, (1.92286, 18.9)),  # 10
        (-31.05346, 0.19625, None),
        (-17.3744, 0.5, (1.772499, 49.6)),
        (18.8544, d13, None),
        (0.0, 0.6, None),  # 14: stop
        (11.58017, 5.5, (1.6935, 53.2)),  # 15
        (-18.33363, 0.15, None),
        (67.16966, 0.8, (1.84666, 23.9)),
        (12.28976, d18, None),
        (14.60839, 3.85, (1.517417, 52.4)),
        (-7.46088, 0.5, (1.84666, 23.9)),  # 20
        (-12.39644, d21, None),
        (0.0, 2.5, (1.51633, 64.1)),
        (0.0, 2.59528, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, 0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
