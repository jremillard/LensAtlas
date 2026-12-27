"""US10185131B2/example-2: zoom lens, 8 elements, 9.08 to 18.16 mm, f/3.6 to 5.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d16
    1: (9.08, 3.6, 56.07, 9.97, 4.61, 1.34),
    2: (13.15, 4.8, None, 4.07, 4.42, 4.77),
    3: (18.16, 5.8, None, 0.7, 3.74, 9.73),
}

ASPHERES = {  # surface: K, A4, A6
    2: (0.0, -3.94816e-06, -3.59209e-08),
    7: (0.0, -1.48954e-04, -1.15798e-06),
    8: (0.225, 1.19934e-04, -7.57507e-07),
    15: (0.0, 7.84266e-05, 1.28333e-06),
    16: (0.0, 1.40842e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (24.241, 0.8, (1.80139, 45.45)),  # 1
        (10.305, 4.67, None),
        (54.715, 0.8, (1.72916, 54.68)),
        (12.746, 4.73, None),
        (14.608, 2.0, (1.84666, 23.78)),  # 5
        (21.299, d6, None),
        (11.088, 2.96, (1.7432, 49.34)),
        (-24.868, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (-55.769, 0.8, (1.90366, 31.32)),  # 10
        (8.696, 3.26, (1.497, 81.61)),
        (-8.898, d12, None),
        (-21.306, 2.3, (1.63493, 23.9)),
        (-18.159, 3.05, None),
        (-6.991, 1.0, (1.53071, 55.69)),  # 15
        (-16.979, d16, None),
        (0.0, 3.0, (1.51633, 64.14)),
        (0.0, 1.0, None),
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
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
