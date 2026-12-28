"""US8988782B2/example-3: zoom lens, 8 elements, 3.69 to 19.5 mm, f/2.88 to 6.06. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d13, d15, d17
    1: (3.69, 2.88, 41.81, 16.75, 1.08, 1.86, 3.58),
    2: (11.58, 4.47, 18.5, 2.73, 8.55, 3.22, 4.13),
    3: (19.5, 6.06, 11.24, 1.14, 8.85, 13.34, 3.1),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1829.17, -1.74088e-04, 2.8607e-06, -3.25948e-08, 1.94661e-10),
    2: (-1.72657, 8.86009e-04, -1.6838e-05, 2.55783e-07, -2.13899e-09),
    6: (-0.26002, -1.95054e-04, -1.11712e-05, 3.00629e-06, -2.40089e-07),
    7: (-1143.75, 4.08192e-04, -4.09463e-06, 2.16565e-06, -2.42695e-07),
    12: (-0.277497, -1.06955e-04, -1.56331e-05, 2.86732e-07, 1.4509e-07),
    15: (1.58372, -2.52075e-04, 8.16426e-06, -1.5482e-06, 6.99933e-08),
    17: (2.47041, 4.39509e-04, -1.64707e-05, 6.58136e-07, -1.05048e-08),
}  # fmt: skip


def rows(d4, d13, d15, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-349.186, 0.7, (1.85135, 40.1)),  # 1
        (4.61, 2.2, None),
        (9.94, 1.65, (2.00272, 19.3)),
        (22.506, d4, None),
        (0.0, -0.3, None),  # 5
        (6.052, 1.32, (1.83441, 37.3)),
        (-459.909, 0.2, None),
        (8.648, 1.1, (1.497, 81.5)),
        (26.607, 0.4, (1.92286, 20.9)),
        (4.759, 1.23, None),  # 10
        (-50.367, 1.0, (1.55332, 71.7)),
        (-6.834, 0.5, None),
        (0.0, d13, None),  # 13: stop
        (22.181, 0.7, (1.55332, 71.7)),
        (10.223, d15, None),  # 15
        (22.546, 1.58, (1.58313, 59.4)),
        (-16.9, d17, None),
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
