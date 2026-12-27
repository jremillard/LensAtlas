"""US10908400B2/example-11: zoom lens, 9 elements, 2.32 to 11.2 mm, f/1.44 to 2.39. RayOptics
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
    1: (2.32, 1.44, 39.7, 0.94, 9.58, 5.4, 1.6),
    2: (6.82, 1.91, None, 7.94, 2.58, 3.35, 3.65),
    3: (11.2, 2.39, None, 9.28, 1.24, 1.3, 5.7),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    11: (0.0, -9.20439e-04, -1.83244e-05, 1.20367e-06, -1.2865e-07, 2.418e-09),
    12: (0.0, 8.51021e-04, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d10, d17):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.105, 3.7, (1.7725, 49.6)),  # 1
        (-65.729, 0.7, (1.95906, 17.5)),
        (336.527, d3, None),
        (-171.93, 0.4, (1.95375, 32.3)),
        (4.408, 2.19, None),  # 5
        (-8.233, 0.35, (1.91082, 35.3)),
        (60.415, 0.43, None),
        (21.515, 1.29, (1.95906, 17.5)),
        (-17.462, d9, None),
        (0.0, d10, None),  # 10: stop
        (4.979, 3.01, (1.55332, 71.7)),
        (-12.434, 0.15, None),
        (4.832, 1.75, (1.497, 81.5)),
        (25.948, 0.35, (2.001, 29.1)),
        (3.451, 0.65, None),  # 15
        (5.575, 1.6, (1.497, 81.5)),
        (-10.43, d17, None),
        (0.0, 1.1, (1.51633, 64.1)),
        (0.0, 1.81, None),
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
