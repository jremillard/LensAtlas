"""US7830612B2/example-4: zoom lens, 13 elements, 6 to 99.98 mm, f/2.9 to 4.36. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d18, d21, d24
    1: (6.0, 2.9, 30.77, 0.7, 19.83, 1.5, 9.15, 8.19),
    2: (24.02, 3.29, 8.46, 23.55, 3.89, 3.94, 7.92, 15.12),
    3: (99.98, 4.36, 2.05, 38.58, 1.47, 4.18, 20.8, 5.32),
}

ASPHERES = {  # surface: K, A4, A6, A8
    13: (-1.19364, 2.35674e-05, -7.558e-07, 8.6582e-08),
    14: (-1554.14, -3.64989e-05, 3.74564e-06, 2.59198e-08),
}  # fmt: skip


def rows(d5, d11, d18, d21, d24):
    """Surfaces 1 to 26: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (70.878, 1.3, (1.8061, 33.3)),  # 1
        (32.968, 4.7, (1.497, 81.5)),
        (-111.35, 0.1, None),
        (26.866, 2.4, (1.60311, 60.6)),
        (54.549, d5, None),  # 5
        (26.963, 0.7, (1.883, 40.8)),
        (6.026, 2.6, None),
        (-20.552, 0.6, (1.6968, 55.5)),
        (23.424, 0.4, None),
        (12.212, 1.7, (1.92286, 18.9)),  # 10
        (39.217, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (15.113, 2.0, (1.6935, 53.2)),
        (-110.436, 3.0, None),
        (45.026, 0.6, (1.84666, 23.9)),  # 15
        (11.428, 0.27, None),
        (11.905, 2.0, (1.60311, 60.6)),
        (-19.292, d18, None),
        (25.973, 1.2, (1.76182, 26.5)),
        (30.131, 0.6, (1.60311, 60.6)),  # 20
        (9.597, d21, None),
        (18.697, 3.2, (1.804, 46.6)),
        (-13.236, 0.6, (1.80518, 25.4)),
        (-61.067, d24, None),
        (0.0, 0.5, (1.51633, 64.1)),  # 25
        (0.0, 0.45, None),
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
    # From surface 24, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[23:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
