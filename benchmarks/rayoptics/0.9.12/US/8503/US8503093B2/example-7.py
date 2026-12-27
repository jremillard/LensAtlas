"""US8503093B2/example-7: zoom lens, 6 elements, 3.63 to 15.4 mm, f/2.79 to 6.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5

POSITIONS = {  # focal length, F-number, half field, d4, d10, d14
    1: (3.63, 2.79, 43.28, 9.136, 2.991, 0.764726),
    2: (7.48, 4.12, None, 3.354, 6.974, 0.769358),
    3: (15.4, 6.88, None, 0.547, 15.179, 0.786095),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    3: (4.645, 8.6211e-05, -2.1308e-04, 2.6762e-05, -1.2594e-07),
    4: (0.0, -9.2497e-04, -2.0163e-04, 3.0631e-05, -8.6828e-07),
    6: (1.043, -3.023e-03, -1.8165e-04, -9.9188e-06, 0.0),
    7: (-7.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 9.2424e-04, -6.6053e-05, 1.9619e-06, 0.0),
}  # fmt: skip


def rows(d4, d10, d14):
    """Surfaces 1 to 14: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-98.8377, 0.7, (1.741, 52.7)),  # 1
        (3.978, 1.3, None),
        (11.999, 1.65, (1.632, 23.4)),
        (-281.3669, d4, None),
        (0.0, 0.0, None),  # 5: stop
        (4.3972, 1.25, (1.59201, 67.1)),
        (-9.5474, 0.1, None),
        (4.0, 1.25, (1.7725, 49.6)),
        (77.2082, 0.4, (1.90366, 31.3)),
        (2.3927, d10, None),  # 10
        (20.6616, 1.6, (1.5311, 56)),
        (-10.2673, 1.247, None),
        (0.0, 0.71, (1.5168, 64.1)),
        (0.0, d14, None),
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
    lens = build(table, focal / f_number, angle or 0.0)
    out[f"f_{position}"] = first_order(lens).efl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
