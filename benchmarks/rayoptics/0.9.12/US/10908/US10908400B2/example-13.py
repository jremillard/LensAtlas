"""US10908400B2/example-13: zoom lens, 9 elements, 2.36 to 14.14 mm, f/1.44 to 2.56. RayOptics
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
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d3, d9, d10, d17
    1: (2.36, 1.44, 37.1, 0.82, 12.92, 5.48, 1.72),
    2: (8.45, 2.0, None, 11.1, 3.02, 3.46, 3.74),
    3: (14.14, 2.56, None, 12.47, 1.0, 1.45, 5.75),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -7.98794e-04, -1.88755e-05, 1.06394e-06, -1.28564e-07, 2.7667e-09),
    12: (0.0, 6.97932e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.53, 3.33, (1.7725, 49.6)),  # 1
        (-287.38, 0.7, (1.95906, 17.5)),
        (91.28, d3, None),
        (23.352, 0.4, (2.0509, 26.9)),
        (4.468, 2.83, None),  # 5
        (-9.213, 0.35, (1.83481, 42.7)),
        (88.329, 0.33, None),
        (19.511, 1.29, (1.98738, 16.4)),
        (-26.019, d9, None),
        (0.0, d10, None),  # 10: stop
        (4.945, 2.5, (1.55332, 71.7)),
        (-13.459, 0.15, None),
        (4.228, 2.12, (1.497, 81.5)),
        (49.391, 0.35, (2.001, 29.1)),
        (2.99, 0.62, None),  # 15
        (5.476, 1.4, (1.497, 81.5)),
        (-12.319, d17, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 1.22, None),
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
