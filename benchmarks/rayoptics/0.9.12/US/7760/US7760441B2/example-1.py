"""US7760441B2/example-1: zoom lens, 8 elements, 6.46 to 31.25 mm, f/3.7 to 5.89. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d3, d8, d13, d15
    1: (6.46, 3.7, 32.39, 0.41, 8.59, 2.95, 4.14),
    2: (9.42, 4.69, 22.85, 1.5, 6.91, 8.12, 2.81),
    3: (14.09, 5.04, 15.14, 5.13, 4.68, 9.0, 3.91),
    4: (21.02, 5.51, 10.19, 8.49, 3.25, 11.15, 3.51),
    5: (31.25, 5.89, 6.94, 11.16, 1.4, 12.74, 3.33),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-8.273, 1.02528e-05, 2.23537e-07, -6.92546e-09, 6.31578e-11),
    4: (-71.439, 3.06012e-04, 2.11113e-05, -1.01947e-06, 1.38358e-08),
    5: (0.975, 2.34067e-03, -1.70768e-04, 1.65358e-05, -5.19352e-07),
    10: (-4.225, 1.73712e-03, -2.15108e-04, 7.54343e-07, 6.66853e-09),
    11: (5.493, 7.36536e-04, -8.38739e-05, 5.33716e-07, 5.34934e-10),
    14: (-80.176, 1.25061e-03, -5.40302e-05, 1.77633e-06, -2.69508e-08),
}  # fmt: skip


def rows(d3, d8, d13, d15):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (19.348, 0.8, (1.84666, 23.78)),  # 1
        (13.468, 3.07, (1.58233, 59.3)),
        (-46.885, d3, None),
        (-14.693, 0.7, (1.52542, 55.78)),
        (8.596, 2.36, None),  # 5
        (-7.064, 0.41, (1.61772, 49.81)),
        (32.985, 1.21, (1.92286, 18.9)),
        (-32.985, d8, None),
        (0.0, -0.1, None),  # 9: stop
        (5.318, 2.41, (1.58233, 59.3)),  # 10
        (-9.464, 0.34, None),
        (6.861, 1.48, (1.92286, 18.9)),
        (3.451, d13, None),
        (19.426, 2.47, (1.52542, 55.78)),
        (-16.727, d15, None),  # 15
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),
        (0.0, 0.59, None),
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
    # From surface 15, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[14:-1])
    )
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
