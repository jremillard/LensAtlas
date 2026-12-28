"""US12360349B2/example-3: zoom lens, 14 elements, 9.29 to 17.45 mm, f/4.12. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d10, d22, d24
    1: (9.29, 4.12, 63.94, 20.2, 2.53, 16.71),
    2: (13.3, 4.12, 56.38, 8.4, 4.9, 19.85),
    3: (17.45, 4.12, 51.11, 1.84, 7.27, 23.0),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (0.0, 1.92621e-05, -1.86286e-08, -8.89542e-11, 4.12893e-13, -5.43799e-16, 2.32884e-19),
    2: (-3.02767, 6.83449e-05, -8.55642e-08, 7.17943e-10, -6.79416e-12, 2.8484e-14, -3.8625e-17),
    23: (0.0, -3.68849e-05, 9.41564e-09, 1.1434e-09, -1.58117e-11, 8.24714e-14, 0.0),
}  # fmt: skip


def rows(d10, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (41.524, 2.0, (1.7949, 47.8)),  # 1
        (18.041, 5.22, None),
        (27.945, 1.2, (2.001, 29.1)),
        (14.785, 5.44, None),
        (40.461, 1.0, (1.72916, 54.7)),  # 5
        (16.136, 6.21, None),
        (-32.454, 0.8, (1.497, 81.5)),
        (21.581, 0.2, None),
        (21.295, 5.64, (1.74171, 35.7)),
        (-54.446, d10, None),  # 10
        (0.0, 1.29, None),  # 11: stop
        (17.175, 1.0, (1.98612, 16.5)),
        (12.309, 5.39, (1.51742, 52.4)),
        (-16.21, 1.0, (1.90043, 37.4)),
        (13.455, 5.9, (1.8081, 22.8)),  # 15
        (-33.138, 0.15, None),
        (14.137, 1.2, (2.0509, 26.9)),
        (10.995, 8.0, (1.497, 81.5)),
        (-39.495, 0.15, None),
        (22.991, 1.2, (1.95375, 32.3)),  # 20
        (9.977, 11.97, (1.43875, 94.7)),
        (-106.448, d22, None),
        (55.339, 1.2, (2.001, 29.1)),
        (29.465, d24, None),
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
