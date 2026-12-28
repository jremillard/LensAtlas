"""US8456751B2/table-3: zoom lens, 14 elements, 8.05 to 15.07 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d10, d25, d27
    1: (8.05, 4.12, 87.5, 20.21, 0.19, 40.25),
    2: (11.84, 4.12, 87.5, 8.6, 2.37, 47.75),
    3: (15.07, 4.12, 87.5, 3.3, 4.25, 54.25),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    9: (0.0, -4.97134e-06, -6.72678e-09, -4.90505e-10, 9.41652e-12, -5.79006e-14),
}  # fmt: skip


def rows(d10, d25, d27):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0, 2.5, (1.804, 46.6)),  # 1
        (17.284, 14.71, None),
        (147.251, 1.61, (1.59282, 68.6)),
        (21.509, 6.37, None),
        (-88.56, 1.36, (1.59282, 68.6)),  # 5
        (31.212, 0.15, None),
        (22.742, 7.41, (1.80518, 25.4)),
        (-99.973, 5.82, None),
        (-31.998, 1.2, (1.85135, 40.1)),
        (-900.0, d10, None),  # 10
        (0.0, 1.46, None),
        (45.129, 1.59, (1.883, 40.8)),
        (-92.908, 1.85, None),
        (0.0, 1.7, None),  # 14: stop
        (-18.989, 0.75, (1.883, 40.8)),  # 15
        (31.482, 3.6, (1.51823, 58.9)),
        (-19.695, 0.2, None),
        (205.131, 4.29, (1.48749, 70.2)),
        (-12.187, 0.8, (1.883, 40.8)),
        (-26.863, 0.2, None),  # 20
        (490.055, 3.3, (1.5927, 35.3)),
        (-21.668, 0.35, None),
        (0.0, 0.93, (1.834, 37.2)),
        (28.2, 4.77, (1.497, 81.5)),
        (-31.469, d25, None),  # 25
        (0.0, 1.49, (1.48749, 70.2)),
        (-111.396, d27, None),
    ]


def build(table, epd, angle):
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
