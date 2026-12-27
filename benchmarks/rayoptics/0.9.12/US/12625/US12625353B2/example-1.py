"""US12625353B2/example-1: zoom lens, 11 elements, 14.4 to 29.1 mm, f/4.1 to 6.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d6, d15, d19
    1: (14.4, 4.1, 43.34, 16.23, 1.45, 3.98),
    2: (20.23, 5.04, None, 8.82, 2.48, 10.37),
    3: (29.1, 6.4, None, 1.41, 6.02, 14.24),
}

ASPHERES = {  # surface: K, A4, A6, A8
    3: (0.0, -8.12193e-05, 8.99724e-07, -1.19209e-08),
    4: (0.0, -1.2841e-04, 3.6915e-07, -1.09948e-08),
    18: (0.0, 2.77887e-04, 6.15575e-06, -2.56537e-08),
    19: (0.0, 2.14784e-04, 3.85389e-06, -2.47687e-08),
}  # fmt: skip


def rows(d6, d15, d19):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (235.833, 1.0, (1.7725, 49.6)),  # 1
        (10.085, 4.16, None),
        (-895.559, 2.5, (1.5311, 55.9)),
        (44.647, 1.74, None),
        (64.099, 1.78, (2.0509, 26.9)),  # 5
        (-162.178, d6, None),
        (-459.615, 2.29, (1.48749, 70.2)),
        (-33.943, 4.0, None),
        (18.56, 3.57, (1.6968, 55.5)),
        (-16.15, 1.0, (1.90043, 37.4)),  # 10
        (-62.644, 1.84, None),
        (0.0, 4.68, None),  # 12: stop
        (25.922, 1.0, (1.83481, 42.7)),
        (8.456, 4.21, (1.497, 81.5)),
        (-26.343, d15, None),  # 15
        (-34.878, 0.8, (1.61772, 49.8)),
        (139.823, 4.14, None),
        (-9.417, 2.0, (1.5311, 55.9)),
        (-12.991, d19, None),
        (-120.0, 4.63, (1.63854, 55.4)),  # 20
        (-24.348, 11.5, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
