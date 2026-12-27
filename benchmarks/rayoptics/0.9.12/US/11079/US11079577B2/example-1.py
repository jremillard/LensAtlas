"""US11079577B2/example-1: zoom lens, 14 elements, 22.7 to 67.9 mm, f/2.92. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d5, d8, d11, d17, d20, d22, d24
    1: (22.7, 2.92, 45.55, 63.985, 1.0, 1.9, 20.431, 8.701, 7.699, 11.754998),
    2: (50.0, 2.92, None, 10.998, 1.763, 12.973, 12.752, 16.48, 9.815, 20.188188),
    3: (67.9, 2.92, None, 3.1, 1.0, 26.707, 12.052, 16.78, 6.069, 25.262706),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    2: (-1.0, 2.97162e-06, 1.6251e-09, 2.42658e-13, 4.56491e-16, 8.0265e-19),
    22: (0.0, 8.43912e-06, 6.6889e-10, 1.69267e-11, -5.36609e-14, 0.0),
    23: (0.0, 8.13845e-06, -4.05875e-09, 1.66491e-11, -5.84964e-14, 0.0),
}  # fmt: skip


def rows(d5, d8, d11, d17, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (270.0, 2.9, (1.74389, 49.53)),  # 1
        (33.2562, 13.215, None),
        (-1900.2102, 2.1, (1.59349, 67)),
        (35.8236, 7.7, (2.001, 29.12)),
        (79.6938, d5, None),  # 5
        (271.3181, 7.4, (1.83481, 42.73)),
        (-36.9149, 1.5, (1.7552, 27.57)),
        (-164.0, d8, None),
        (39.7511, 1.5, (1.85, 27.03)),
        (25.6246, 10.8, (1.59319, 67.9)),  # 10
        (-134.6401, d11, None),
        (0.0, 2.35, None),  # 12: stop
        (-65.9523, 1.3, (1.801, 34.92)),
        (18.5797, 4.7, (1.90366, 31.27)),
        (51.6074, 0.919, None),  # 15
        (45.9293, 2.5, (1.94595, 17.98)),
        (120.0, d17, None),
        (47.535, 7.1, (1.48749, 70.31)),
        (-24.2409, 1.3, (1.69895, 30.13)),
        (-74.7188, d20, None),  # 20
        (113.0, 4.2, (1.58913, 61.15)),
        (-108.0, d22, None),
        (-30.5616, 1.5, (1.58913, 61.15)),
        (-81.9388, d24, None),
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
