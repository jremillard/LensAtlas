"""US10295805B2/table-21: zoom lens, 17 elements, 11.29 to 17.62 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 18

POSITIONS = {  # focal length, F-number, half field, d12, d17, d21, d29
    1: (11.29, 2.8, 52.6, 13.152, 5.514, 6.876, 36.717469),
    2: (14.03, 2.8, 45.4, 7.031, 9.171, 3.937, 41.101315),
    3: (17.62, 2.8, 38.6, 1.712, 11.778, 0.989, 48.221731),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    4: (-1.0, 8.24e-06, -5.831e-08, 1.814e-10, -1.351e-12, 1.753e-15),
    23: (0.0, 3.195e-05, -1.829e-07, -6.981e-11, 4.274e-12, 0.0),
    24: (0.0, 9.289e-07, -1.595e-07, -3.974e-10, 7.327e-12, -1.026e-14),
}  # fmt: skip


def rows(d12, d17, d21, d29):
    """Surfaces 1 to 29: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (43.138, 1.91, (1.74649, 51.7)),  # 1
        (25.541, 0.18, None),
        (24.617, 3.0, (1.52538, 56.3)),
        (12.994, 6.408, None),
        (24.619, 1.7, (1.816, 46.6)),  # 5
        (15.043, 8.527, None),
        (-33.246, 1.006, (1.81, 46.5)),
        (18.703, 4.929, (1.54, 46)),
        (259.129, 0.5, None),
        (32.222, 9.18, (1.54018, 47.3)),  # 10
        (-16.233, 1.2, (1.804, 46.6)),
        (-36.494, d12, None),
        (35.666, 1.0, (1.85, 28.4)),
        (18.999, 4.78, (1.6, 38.5)),
        (-68.298, 4.881, None),  # 15
        (76.994, 2.58, (1.60342, 38)),
        (-123.191, d17, None),
        (0.0, 2.861, None),  # 18: stop
        (-35.715, 1.22, (1.804, 46.6)),
        (23.114, 3.013, (1.84666, 23.8)),  # 20
        (118.817, d21, None),
        (26.463, 6.224, (1.497, 81.6)),
        (-27.281, 0.25, None),
        (-95.033, 0.2, (1.52972, 42.7)),
        (-85.453, 1.2, (1.9165, 31.6)),  # 25
        (21.052, 6.392, (1.497, 81.6)),
        (-75.84, 0.15, None),
        (64.56, 6.759, (1.497, 81.6)),
        (-30.148, d29, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
