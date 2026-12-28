"""US11835698B2/example-4: zoom lens, 10 elements, 28.84 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 10

POSITIONS = {  # focal length, F-number, half field, d4, d6, d15, d17, d19
    1: (28.84, 2.91, 32.68, 39.54, 7.16, 1.18, 7.19, 9.97),
    2: (37.16, 2.91, 29.0, 24.18, 7.52, 1.48, 7.99, 13.25),
    3: (67.9, 2.91, 17.67, 0.87, 6.8, 1.15, 11.56, 25.53),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    18: (0.0, -5.66177e-05, 1.43126e-06, -1.27451e-08, 6.21456e-11, -1.22837e-13),
    19: (0.0, -4.8952e-05, 1.04997e-06, -8.6128e-09, 3.71921e-11, -6.60608e-14),
}  # fmt: skip


def rows(d4, d6, d15, d17, d19):
    """Surfaces 1 to 19: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-143.018, 1.75, (1.7725, 49.6)),  # 1
        (32.312, 2.16, None),
        (35.717, 4.55, (1.84666, 23.8)),
        (60.204, d4, None),
        (48.911, 4.77, (1.54072, 47.2)),  # 5
        (-68.431, d6, None),
        (30.129, 8.11, (1.59522, 67.7)),
        (-35.015, 1.15, (2.001, 29.1)),
        (219.719, 5.51, None),
        (0.0, 4.78, None),  # 10: stop
        (-101.38, 1.15, (1.58267, 46.4)),
        (16.75, 9.31, (1.497, 81.5)),
        (-44.21, 5.92, None),
        (35.21, 4.38, (1.85026, 32.3)),
        (-59.704, d15, None),  # 15
        (-515.642, 0.75, (1.7725, 49.6)),
        (61.351, d17, None),
        (-18.97, 1.7, (1.90525, 35)),
        (-107.214, d19, None),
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
