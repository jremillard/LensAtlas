"""US8873169B2/embodiment-3: zoom lens, 10 elements, 5.13 to 49 mm, f/3.36 to 6.08. RayOptics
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

POSITIONS = {  # focal length, F-number, half field, d3, d7, d14, d16, d19
    1: (5.13, 3.36, 37.52, 1.02, 14.77, 1.0, 1.2, 6.87),
    2: (16.66, 4.67, None, 10.33, 4.95, 3.12, 5.26, 8.36),
    3: (49.0, 6.08, None, 18.67, 0.95, 4.61, 14.64, 2.95),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (-1228.02, -2.19988e-05, 5.18159e-07, -6.21518e-09, 3.31735e-11),
    4: (-60.6367, -4.68198e-04, 1.30669e-05, 3.99678e-08, -4.01391e-09),
    5: (-0.883708, -2.73111e-04, 1.75621e-06, 6.74486e-07, 1.04767e-08),
    8: (-0.230247, 3.34672e-04, 4.87173e-05, 1.42402e-06, 2.27189e-07),
    9: (611.738, 1.04239e-03, 7.94055e-05, -1.80702e-06, 5.97972e-07),
}  # fmt: skip


def rows(d3, d7, d14, d16, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (18.753, 0.8, (1.95906, 17.5)),  # 1
        (15.707, 3.1, (1.55332, 71.7)),
        (-160.894, d3, None),
        (-64.14, 0.7, (2, 40)),
        (4.871, 2.5, None),  # 5
        (9.816, 1.0, (1.95906, 17.5)),
        (19.152, d7, None),
        (7.197, 1.3, (1.58313, 59.4)),
        (-94.659, 0.92, None),
        (0.0, 1.48, None),  # 10: stop
        (12.242, 0.5, (1.92286, 18.9)),
        (7.287, 0.45, None),
        (198.604, 1.4, (1.60311, 60.6)),
        (-8.528, d14, None),
        (295.69, 0.5, (1.7725, 49.6)),  # 15
        (17.091, d16, None),
        (10.318, 1.6, (1.7725, 49.6)),
        (60.617, 0.5, (1.95906, 17.5)),
        (22.477, d19, None),
        (0.0, 0.8, (1.51633, 64.1)),  # 20
        (0.0, 0.9, None),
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
    # From surface 19, the last one with power, with the plates as thickness / index.
    out[f"bf_{position}"] = first_order(lens).bfl + (
        sum(t / (glass[0] if glass else 1) for _, t, glass in table[18:-1])
    )
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
