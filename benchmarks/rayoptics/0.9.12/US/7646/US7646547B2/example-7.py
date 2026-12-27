"""US7646547B2/example-7: zoom lens, 7 elements, 6.8 to 19.6 mm, f/3.02 to 6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 4

POSITIONS = {  # focal length, F-number, half field, d3, d10, d12
    1: (6.8, 3.02, 32.005, 10.54, 3.08, 2.35),
    2: (13.73, 4.68, None, 3.85, 10.13, 1.72),
    3: (19.6, 6.0, None, 1.59, 15.15, 1.49),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (0.0, 1.92159e-04, 4.30887e-06, -1.22142e-07, 1.24604e-10),
    2: (-0.594, 5.50339e-05, -2.06673e-05, 5.14911e-07, 0.0),
    3: (0.0, -1.07581e-05, 0.0, 0.0, 0.0),
    5: (0.0, -5.46476e-06, 4.75856e-05, -8.22022e-06, 5.24732e-07),
    7: (0.0, 9.79257e-04, 3.00855e-05, -2.56486e-06, 1.36875e-07),
    12: (0.0, 7.34585e-04, -2.93842e-05, 8.41145e-07, -9.79956e-09),
}  # fmt: skip


def rows(d3, d10, d12):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-13.115, 0.5, (1.497, 81.54)),  # 1
        (13.089, 1.15, (1.84666, 23.78)),
        (19.241, d3, None),
        (0.0, -0.04, None),  # 4: stop
        (8.477, 1.6, (1.72916, 54.68)),  # 5
        (-12.993, 1.2, (1.497, 81.54)),
        (22.664, 0.1, None),
        (6.856, 1.75, (1.83481, 42.71)),
        (-11.411, 1.79, (1.80518, 25.42)),
        (4.409, d10, None),  # 10
        (25.0, 1.9, (1.8061, 40.92)),
        (-11.147, d12, None),
        (0.0, 0.4, (1.54771, 62.84)),
        (0.0, 0.5, None),
        (0.0, 0.5, (1.51633, 64.14)),  # 15
        (0.0, 0.42, None),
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
