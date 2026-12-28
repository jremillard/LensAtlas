"""US8896930B2/example-3: zoom lens, 11 elements, 4 to 63.66 mm, f/1.85 to 3.3. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d11, d14, d17
    1: (4.0, 1.85, 29.34, 0.7, 25.62, 5.82, 1.59),
    2: (37.98, 2.9, 3.39, 21.93, 4.39, 2.74, 4.66),
    3: (63.66, 3.3, 2.02, 24.82, 1.5, 5.91, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    13: (-1.61404, -1.86633e-05, 2.55237e-06, -6.23835e-08, 1.26776e-09),
    14: (0.0, 5.10805e-05, 1.63442e-06, 0.0, 0.0),
    18: (0.0, -3.14074e-06, 4.19374e-06, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d11, d14, d17):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (52.181, 1.0, (1.84666, 23.9)),  # 1
        (26.676, 4.7, (1.60311, 60.6)),
        (-544.079, 0.18, None),
        (24.92, 3.12, (1.72916, 54.7)),
        (68.982, d5, None),  # 5
        (62.312, 0.65, (1.883, 40.8)),
        (5.847, 2.56, None),
        (-21.65, 0.6, (1.804, 46.6)),
        (17.646, 0.44, None),
        (12.073, 1.54, (1.92286, 18.9)),  # 10
        (73.728, d11, None),
        (0.0, 1.3, None),  # 12: stop
        (18.602, 1.74, (1.6935, 53.2)),
        (-48.847, d14, None),
        (12.623, 0.6, (1.80518, 25.4)),  # 15
        (6.184, 3.02, (1.60311, 60.6)),
        (-22.932, d17, None),
        (40.075, 0.8, (1.66998, 39.3)),
        (7.105, 3.03, None),
        (10.719, 1.86, (1.60311, 60.6)),  # 20
        (-57.581, 4.31, None),
        (0.0, 2.4, (1.51633, 64.1)),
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
    lens = build(table, focal / f_number, angle)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 21, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[20:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
