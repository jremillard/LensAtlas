"""US12724253B2/example-2: zoom lens, 9 elements, 3.48 to 17.13 mm, f/1.44 to 2.58. RayOptics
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
STOP = 6

POSITIONS = {  # focal length, F-number, half field, d5, d13, d15
    1: (3.48, 1.44, 57.33, 32.71, 1.78, 1.07),
    2: (9.74, 2.23, None, 7.52, 2.53, 9.45),
    3: (17.13, 2.58, None, 0.78, 10.59, 10.51),
}

ASPHERES = {  # surface: K, A4
    3: (1.28585, 2.45808e-05),
    7: (-1.93828, 7.55192e-05),
    8: (-0.90892, 9.41364e-05),
    15: (-1.09444, 4.35236e-05),
}  # fmt: skip


def rows(d5, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (56.058, 0.98, (1.6968, 55.5)),  # 1
        (9.735, 7.38, None),
        (-24.519, 0.68, (1.76802, 49.2)),
        (27.444, 2.1, (1.95906, 17.5)),
        (1715.781, d5, None),  # 5
        (0.0, 0.08, None),  # 6: stop
        (11.055, 3.68, (1.59201, 67)),
        (-39.998, 0.87, None),
        (23.181, 3.61, (2.001, 29.1)),
        (-14.983, 0.6, (1.85478, 24.8)),  # 10
        (8.242, 2.91, None),
        (13.11, 3.96, (1.497, 81.5)),
        (-15.918, d13, None),
        (-20.364, 0.91, (1.4971, 81.6)),
        (-36.032, d15, None),  # 15
        (10.707, 1.59, (1.6968, 55.5)),
        (11.851, 2.61, None),
        (0.0, 0.8, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
