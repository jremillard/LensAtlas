"""US8958007B2/example-1: zoom lens, 10 elements, 18.5 to 50 mm, f/3.6 to 5.8. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d10, d12, d21
    1: (18.5, 3.6, 36.44, 35.06, 2.66, 1.74, 37.79),
    2: (31.23, 4.44, 23.63, 12.95, 3.0, 1.39, 50.64),
    3: (50.0, 5.8, 15.28, 1.27, 3.52, 0.88, 69.91),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    20: (0.0, -3.6271e-05, 1.40293e-08, -3.64554e-09, 4.3702e-11),
}  # fmt: skip


def rows(d8, d10, d12, d21):
    """Surfaces 1 to 21: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (174.849, 3.3, (1.51633, 64.1)),  # 1
        (-596.7, 0.5, None),
        (37.034, 1.5, (1.7725, 49.6)),
        (16.733, 7.18, None),
        (187.93, 1.2, (1.7725, 49.6)),  # 5
        (24.15, 4.68, None),
        (24.542, 3.2, (1.78472, 25.7)),
        (47.138, d8, None),
        (71.775, 2.0, (1.48749, 70.2)),
        (-154.298, d10, None),  # 10
        (-32.928, 0.9, (1.7725, 49.6)),
        (-218.827, d12, None),
        (25.357, 2.8, (1.60311, 60.6)),
        (-61.937, 1.04, None),
        (0.0, 1.0, None),  # 15: stop
        (17.813, 2.5, (1.62299, 58.2)),
        (51.6, 3.12, None),
        (-84.742, 0.7, (1.738, 32.3)),
        (18.328, 2.46, None),
        (44.289, 2.5, (1.58313, 59.4)),  # 20
        (-34.47, d21, None),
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
