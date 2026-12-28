"""US11448862B2/embodiment-4: zoom lens, 17 elements, 56.9 to 241.3 mm, f/4.68 to 6.55. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d10, d21, d24, d26, d30
    1: (56.9, 4.68, 13.5, 1.39, 11.64, 8.0, 12.84, 13.5, 13.47),
    2: (130.0, 5.88, 6.0, 39.62, 8.48, 4.17, 17.94, 7.68, 21.19),
    3: (241.3, 6.55, 3.24, 52.46, 1.51, 1.0, 16.63, 1.0, 39.32),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    27: (0.0, 1.35565e-05, 5.97629e-08, -1.22936e-09, 1.834e-11, -8.70844e-14),
}  # fmt: skip


def rows(d5, d10, d21, d24, d26, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (50.864, 4.08, (1.497, 81.5)),  # 1
        (307.519, 0.15, None),
        (53.5, 1.5, (1.883, 40.8)),
        (31.167, 5.25, (1.497, 81.5)),
        (180.861, d5, None),  # 5
        (-246.352, 0.8, (1.76385, 48.5)),
        (12.863, 2.58, (1.85478, 24.8)),
        (53.53, 0.61, None),
        (-132.104, 0.7, (1.76385, 48.5)),
        (44.839, d10, None),  # 10
        (0.0, 0.1, None),  # 11: stop
        (61.385, 1.71, (1.7725, 49.6)),
        (-71.862, 0.15, None),
        (28.076, 2.36, (1.497, 81.5)),
        (-42.418, 0.8, (2.0509, 26.9)),  # 15
        (121.058, 7.3, None),
        (240.613, 0.7, (2.0509, 26.9)),
        (21.375, 2.5, (1.51742, 52.4)),
        (-45.645, 0.1, None),
        (25.049, 2.05, (1.834, 37.2)),  # 20
        (-151.724, d21, None),
        (129.389, 1.21, (1.85896, 22.7)),
        (-73.555, 0.7, (1.72916, 54.7)),
        (15.751, d24, None),
        (232.809, 2.91, (1.6968, 55.5)),  # 25
        (-26.286, d26, None),
        (-34.927, 1.29, (1.5311, 55.9)),
        (-34.25, 0.62, None),
        (-23.969, 1.0, (1.61997, 63.9)),
        (90.458, d30, None),  # 30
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
    out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
