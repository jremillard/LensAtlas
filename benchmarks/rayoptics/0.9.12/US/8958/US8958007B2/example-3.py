"""US8958007B2/example-3: zoom lens, 10 elements, 17.5 to 54 mm, f/3.47 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d19, d21
    1: (17.5, 3.47, 37.97, 38.74, 2.82, 0.82, 3.03, 36.59),
    2: (32.05, 4.38, 23.08, 13.3, 2.85, 0.79, 2.8, 51.53),
    3: (54.0, 5.8, 14.2, 1.1, 2.89, 0.75, 2.45, 73.93),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -4.33005e-05, -4.58352e-08, -2.40941e-09, 2.2483e-11),
}  # fmt: skip


def rows(d8, d10, d12, d19, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (214.299, 3.3, (1.48749, 70.2)),  # 1
        (-415.242, 0.5, None),
        (41.824, 1.5, (1.713, 53.9)),
        (17.578, 7.6, None),
        (157.833, 1.2, (1.804, 46.6)),  # 5
        (22.506, 3.84, None),
        (23.6, 3.2, (1.78472, 25.7)),
        (46.417, d8, None),
        (56.673, 2.0, (1.51633, 64.1)),
        (-89.111, d10, None),  # 10
        (-31.019, 0.9, (1.7725, 49.6)),
        (268.018, d12, None),
        (24.791, 3.0, (1.62299, 58.2)),
        (-51.064, 1.04, None),
        (0.0, 0.99, None),  # 15: stop
        (16.606, 2.5, (1.60311, 60.6)),
        (42.631, 2.78, None),
        (-85.541, 0.7, (1.738, 32.3)),
        (19.089, d19, None),
        (45.001, 2.5, (1.58313, 59.4)),  # 20
        (-35.174, d21, None),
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
