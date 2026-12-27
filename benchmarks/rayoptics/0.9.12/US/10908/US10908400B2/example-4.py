"""US10908400B2/example-4: zoom lens, 9 elements, 2.12 to 11.35 mm, f/1.42 to 2.57. RayOptics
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
    1: (2.12, 1.42, 42.5, 1.81, 9.87, 8.75, 1.58),
    2: (7.26, 1.99, None, 11.11, 0.57, 5.08, 5.25),
    3: (11.35, 2.57, None, 10.67, 1.01, 1.4, 8.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -9.52184e-04, -2.14554e-05, 9.1037e-07, -1.04537e-07, 1.13956e-09),
    12: (0.0, 6.01782e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (29.819, 3.08, (1.7725, 49.6)),  # 1
        (-202.547, 0.7, (1.95906, 17.5)),
        (898.16, d3, None),
        (-432.245, 0.4, (1.91082, 35.3)),
        (4.608, 2.11, None),  # 5
        (-11.549, 0.35, (1.76493, 50.2)),
        (34.272, 0.33, None),
        (13.264, 1.02, (1.95906, 17.5)),
        (-322.579, d9, None),
        (0.0, d10, None),  # 10: stop
        (4.929, 2.8, (1.55332, 71.7)),
        (-12.322, 0.15, None),
        (5.964, 2.16, (1.51145, 55.9)),
        (-22.561, 0.35, (2.00087, 26.8)),
        (3.769, 1.05, None),  # 15
        (6.6, 1.7, (1.68035, 41.9)),
        (-12.764, d17, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 1.8, None),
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
