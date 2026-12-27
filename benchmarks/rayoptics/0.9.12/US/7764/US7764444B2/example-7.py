"""US7764444B2/example-7: zoom lens, 5 elements, 5.77 to 22.2 mm, f/3.03 to 6. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d4, d10, d12
    1: (5.77, 3.03, 38.21, 20.32, 4.61, 3.2),
    2: (11.0, 4.04, None, 8.85, 4.93, 6.9),
    3: (22.2, 6.0, None, 1.76, 16.16, 3.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    2: (-0.874, -7.71601e-07, 1.06555e-06, -1.12551e-07, 1.12285e-09),
    6: (-0.337, 3.85561e-04, 3.03587e-05, 1.4161e-06, -1.74735e-08),
    9: (0.0, 2.45896e-03, 2.15918e-04, -1.09896e-05, 4.84776e-06),
    11: (0.0, 2.11122e-04, -2.63091e-05, 8.17161e-07, 0.0),
    12: (0.0, 5.70496e-04, -9.91714e-05, 7.13556e-06, -2.2503e-07),
}  # fmt: skip


def rows(d4, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-37.066, 0.5, (1.834, 37.16)),  # 1
        (5.581, 1.42, None),
        (10.74, 2.0, (2.00069, 25.46)),
        (70.141, d4, None),
        (0.0, -0.51, None),  # 5: stop
        (4.028, 4.17, (1.53113, 55.3)),
        (-8.036, 0.1, None),
        (-9.359, 0.7, (2.00069, 25.46)),
        (54.813, 0.46, None),
        (0.0, d10, None),  # 10
        (-313.258, 1.0, (1.53113, 55.3)),
        (61.705, d12, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    # From surface 12, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[11:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
