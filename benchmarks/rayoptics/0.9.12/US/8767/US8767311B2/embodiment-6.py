"""US8767311B2/embodiment-6: zoom lens, 7 elements, 3.54 to 9.71 mm, f/3.07 to 6.22. RayOptics
0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d13, d15, d17
    1: (3.54, 3.07, 39.815, 5.56, 1.13, 1.7, 0.05),
    2: (5.57, 4.31, None, 3.59, 2.33, 0.75, 1.76),
    3: (9.71, 6.22, None, 0.45, 3.88, 0.46, 3.65),
}

ASPHERES = {  # surface: K, A4, A6, A8
    2: (0.0, 6.88505e-04, 0.0, 0.0),
    3: (0.0, 2.08932e-04, 7.85502e-05, -1.17154e-06),
    8: (0.0, -1.6783e-03, 3.79238e-04, 0.0),
    9: (0.0, 3.44945e-03, 5.80105e-04, 0.0),
    14: (0.0, -3.89612e-03, -1.332e-03, 0.0),
    15: (0.0, 1e-03, -1.15519e-03, 0.0),
    16: (0.0, -9.62673e-03, -9.50932e-05, 4.952e-05),
    17: (0.0, -1.09946e-04, 0.0, 7.53191e-06),
}  # fmt: skip


def rows(d7, d13, d15, d17):
    """Surfaces 1 to 20: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (0.0, 0.0, None),  # 1
        (11.672, 0.6, (1.864, 40.58)),
        (4.093, 2.24, None),
        (0.0, 5.9, (1.883, 40.76)),
        (0.0, 0.05, None),  # 5
        (3.765, 0.8, (2.0027, 19.32)),
        (3.577, d7, None),
        (3.612, 1.18, (1.497, 81.54)),
        (-9.683, 0.15, None),
        (0.0, 0.2, None),  # 10: stop
        (9.866, 1.0, (1.72916, 54.68)),
        (-8.746, 1.0, (1.5927, 35.31)),
        (3.204, d13, None),
        (48.597, 1.2, (1.497, 81.54)),
        (-3.485, d15, None),  # 15
        (-3.953, 0.45, (1.864, 40.58)),
        (-25.575, d17, None),
        (0.0, 0.5, None),
        (0.0, 0.3, (1.51633, 64.14)),
        (0.0, 0.5, None),  # 20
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
