"""US9804369B2/embodiment-1: zoom lens, 12 elements, 4.82 to 120.36 mm, f/1.65 to 4. RayOptics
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
    1: (4.82, 1.65, 33.97, 0.6, 27.32, 11.23, 7.79),
    2: (41.91, 3.58, 4.43, 21.88, 6.04, 3.8, 15.22),
    3: (120.36, 4.0, 1.55, 26.55, 1.37, 16.97, 2.05),
}

ASPHERES = {  # surface: K, A3, A4, A5, A6, A7
    17: (-1.02686, -1.84598e-05, 0.0, 2.58119e-06, 0.0, 1.1754e-08),
    18: (-12.1069, -3.21956e-05, 0.0, 4.618e-06, 0.0, -1.59425e-08),
}  # fmt: skip


def rows(d7, d15, d20, d23):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (55.0, 1.25, (1.85478, 24.8)),  # 1
        (32.797, 5.73, (1.497, 81.5)),
        (279.125, 0.15, None),
        (34.086, 3.95, (1.497, 81.5)),
        (134.865, 0.1, None),  # 5
        (30.111, 2.67, (1.6968, 55.5)),
        (63.538, d7, None),
        (54.884, 0.5, (1.95375, 32.3)),
        (6.097, 2.16, None),
        (30.843, 0.45, (1.83481, 42.7)),  # 10
        (16.287, 1.52, None),
        (-16.393, 0.45, (1.83481, 42.7)),
        (33.793, 0.15, None),
        (16.874, 1.72, (1.95906, 17.5)),
        (-48.857, d15, None),  # 15
        (0.0, 1.0, None),  # 16: stop
        (10.691, 4.72, (1.58313, 59.5)),
        (-24.394, 1.46, None),
        (21.604, 0.5, (2.00069, 25.5)),
        (10.45, d20, None),  # 20
        (18.509, 3.9, (1.60311, 60.6)),
        (-10.164, 0.5, (2.00069, 25.5)),
        (-17.092, d23, None),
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
