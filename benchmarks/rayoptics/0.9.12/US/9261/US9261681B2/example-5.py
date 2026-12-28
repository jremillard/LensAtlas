"""US9261681B2/example-5: zoom lens, 8 elements, 3.69 to 17.48 mm, f/2.64 to 6.06. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15
    1: (3.69, 2.64, 41.81, 16.76, 1.13, 1.57),
    2: (11.0, 4.28, 19.41, 2.55, 7.81, 2.79),
    3: (17.48, 6.06, 12.5, 0.66, 7.6, 10.89),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-266164000.0, -1.46064e-04, 2.06002e-06, -2.40403e-08, 8.95462e-11),
    2: (-1.66859, 8.20033e-04, -1.36456e-05, 2.16098e-07, -2.91151e-09),
    6: (-0.158098, -1.99139e-04, -1.27164e-05, 5.10984e-07, -2.37163e-07),
    7: (26462.8, 5.29524e-04, -4.85648e-06, -2.0155e-06, -4.68416e-08),
    15: (0.93013, -7.71205e-05, 1.15354e-05, 1.65565e-07, -4.80658e-08),
    17: (1.15001, 3.64953e-04, -1.87223e-05, 4.07414e-07, -2.90444e-09),
}  # fmt: skip


def rows(d4, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (7931.707, 0.7, (1.85135, 40.1)),  # 1
        (4.748, 2.4, None),
        (10.263, 1.84, (2.00272, 19.3)),
        (22.75, d4, None),
        (0.0, -0.3, None),  # 5
        (5.976, 1.04, (1.83441, 37.3)),
        (-520.452, 0.2, None),
        (8.017, 0.99, (1.48749, 70.2)),
        (21.895, 0.4, (1.92286, 20.9)),
        (4.666, 1.1, None),  # 10
        (-48.434, 1.17, (1.497, 81.6)),
        (-6.327, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (20.015, 0.7, (1.55332, 71.7)),
        (9.415, d15, None),  # 15
        (41.575, 1.7, (1.6935, 53.2)),
        (-16.392, 3.7, None),
        (0.0, 0.8, (1.51633, 64.1)),
        (0.0, 0.37, None),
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
    # From surface 17, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[16:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
