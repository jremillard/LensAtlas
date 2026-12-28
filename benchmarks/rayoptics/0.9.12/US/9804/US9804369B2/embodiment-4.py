"""US9804369B2/embodiment-4: zoom lens, 12 elements, 4.78 to 105.09 mm, f/1.65 to 3.5. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d7, d15, d20, d23
    1: (4.78, 1.65, 34.19, 0.6, 26.85, 9.88, 6.86),
    2: (39.36, 3.17, 4.72, 21.51, 5.94, 3.63, 13.11),
    3: (105.09, 3.5, 1.77, 26.09, 1.36, 14.69, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    17: (-1.0032, -2.97831e-06, 0.0, 3.22092e-06, 0.0, 2.35371e-08),
    18: (-14.1855, 2.51531e-06, 0.0, 6.0104e-06, 0.0, -2.41285e-08),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (57.193, 1.25, (1.85478, 24.8)),  # 1
        (30.473, 5.85, (1.497, 81.5)),
        (216.927, 0.15, None),
        (33.402, 3.81, (1.6968, 55.5)),
        (111.16, 0.1, None),  # 5
        (32.975, 2.42, (1.6968, 55.5)),
        (65.793, d7, None),
        (57.135, 0.5, (1.95375, 32.3)),
        (6.353, 2.17, None),
        (29.455, 0.45, (1.83481, 42.7)),  # 10
        (16.502, 1.59, None),
        (-16.63, 0.45, (1.83481, 42.7)),
        (33.212, 0.15, None),
        (17.374, 1.75, (1.95906, 17.5)),
        (-48.984, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (9.702, 4.58, (1.58313, 59.5)),
        (-27.502, 1.51, None),
        (17.893, 0.5, (2.00069, 25.5)),
        (9.08, d20, None),  # 20
        (16.234, 3.85, (1.60311, 60.6)),
        (-9.778, 0.5, (2.00069, 25.5)),
        (-16.945, d23, None),
        (0.0, 1.5, (1.515, 70)),
        (0.0, 3.8, None),  # 25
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
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    # From surface 23, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[22:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
