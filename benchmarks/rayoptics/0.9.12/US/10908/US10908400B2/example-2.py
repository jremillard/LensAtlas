"""US10908400B2/example-2: zoom lens, 9 elements, 2.25 to 12.05 mm, f/1.44 to 2.58. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d3, d10, d11, d17
    1: (2.25, 1.44, 40.5, 0.93, 9.93, 5.51, 2.61),
    2: (7.38, 2.01, None, 8.4, 2.46, 3.25, 4.86),
    3: (12.05, 2.58, None, 9.37, 1.5, 1.0, 7.12),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    12: (0.0, -1.21833e-03, -1.82858e-05, -3.28373e-06, 1.59061e-07, -1.5262e-08),
    13: (0.0, 7.27797e-04, -7.71658e-06, -5.5971e-07, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d10, d11, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (17.479, 4.06, (1.7725, 49.6)),  # 1
        (-177.794, 0.6, (1.95906, 17.5)),
        (122.91, d3, None),
        (123.06, 0.4, (2.001, 29.1)),
        (4.45, 2.54, None),  # 5
        (-12.523, 0.35, (1.91082, 35.3)),
        (143.825, 0.15, None),
        (12.891, 1.6, (1.95906, 17.5)),
        (-21.209, 0.4, (1.83481, 42.7)),
        (61.424, d10, None),  # 10
        (0.0, d11, None),  # 11: stop
        (4.293, 2.05, (1.76802, 49.2)),
        (-54.59, 0.52, None),
        (6.491, 0.4, (1.95906, 17.5)),
        (3.232, 0.75, None),  # 15
        (8.442, 1.31, (1.48749, 70.2)),
        (-12.106, d17, None),
        (0.0, 1.1, (1.51, 60)),
        (0.0, 1.79, None),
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
