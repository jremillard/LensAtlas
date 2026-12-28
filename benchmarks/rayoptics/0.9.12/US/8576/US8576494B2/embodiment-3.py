"""US8576494B2/embodiment-3: zoom lens, 24 elements, 8 to 132 mm, f/1.88 to 2.5. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 26

POSITIONS = {  # focal length, F-number, half field, d13, d22, d25, d46
    1: (8.0, 1.88, 34.51, 0.84, 39.52, 5.26, 7.523575),
    2: (32.48, 1.88, 9.61, 30.43, 5.91, 9.28, 7.53482),
    3: (132.0, 2.5, 2.39, 42.64, 1.79, 1.19, 7.497605),
}

ASPHERES = {  # surface: K, A3, A4, ... A12
    14: (-5092.01, -1.42185e-06, 4.01061e-05, -1.92628e-06, -1.55724e-08, 2.21013e-08, -4.42447e-09, 4.05526e-10, -7.21946e-12, -1.17668e-12, 5.26878e-14),
}  # fmt: skip


def rows(d13, d22, d25, d46):
    """Surfaces 1 to 46: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-311.357, 2.2, (1.84666, 23.8)),  # 1
        (149.755, 2.59, None),
        (229.221, 2.2, (1.84666, 23.8)),
        (85.557, 12.56, (1.43875, 95)),
        (-176.215, 0.5, None),  # 5
        (215.031, 4.91, (1.94087, 17.4)),
        (1349.482, 6.76, None),
        (153.86, 5.2, (1.43387, 95.1)),
        (-3649.48, 0.15, None),
        (89.29, 9.53, (1.43387, 95.1)),  # 10
        (-244.511, 0.15, None),
        (56.462, 6.18, (1.755, 52.3)),
        (148.903, d13, None),
        (362.476, 1.0, (1.883, 40.8)),
        (12.455, 5.86, None),  # 15
        (-23.132, 4.67, (1.92286, 18.9)),
        (-12.814, 0.75, (1.883, 40.8)),
        (123.434, 0.3, None),
        (39.242, 4.73, (1.65412, 39.7)),
        (-26.843, 1.2, None),  # 20
        (-16.671, 0.75, (1.883, 40.8)),
        (-22.506, d22, None),
        (-24.069, 0.75, (1.755, 52.3)),
        (49.851, 2.91, (1.84649, 23.9)),
        (-285.87, d25, None),  # 25
        (0.0, 1.63, None),  # 26: stop
        (164.927, 4.71, (1.67003, 47.2)),
        (-34.6, 0.2, None),
        (59.197, 3.63, (1.48749, 70.2)),
        (-163.584, 0.15, None),  # 30
        (75.454, 5.89, (1.50127, 56.5)),
        (-31.119, 1.2, (1.883, 40.8)),
        (1000.656, 32.0, None),
        (69.168, 6.29, (1.497, 81.5)),
        (-37.293, 0.47, None),  # 35
        (-66.586, 1.4, (1.83403, 37.2)),
        (24.164, 6.83, (1.48749, 70.2)),
        (-433.599, 2.67, None),
        (56.136, 6.23, (1.50127, 56.5)),
        (-27.775, 1.4, (1.883, 40.8)),  # 40
        (-63.618, 1.4, None),
        (39.02, 4.31, (1.50127, 56.5)),
        (-109.144, 4.0, None),
        (0.0, 33.0, (1.60859, 46.4)),
        (0.0, 13.2, (1.51633, 64.2)),  # 45
        (0.0, d46, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
