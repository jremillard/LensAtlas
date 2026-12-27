"""US9134517B2/example-10: zoom lens, 13 elements, 14.3 to 97.86 mm, f/3.7 to 6.43. RayOptics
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
STOP = 16

POSITIONS = {  # focal length, F-number, half field, d5, d13, d19, d23
    1: (14.3, 3.7, 42.04, 0.5, 13.67, 1.98, 2.62),
    2: (37.4, 5.6, None, 11.95, 5.63, 5.08, 12.22),
    3: (97.86, 6.43, None, 28.5, 0.5, 7.23, 14.05),
}

ASPHERES = {  # surface: K, A4, A6
    14: (-0.369, -5.25719e-05, 4.91052e-07),
    15: (0.0, 1.39451e-04, 0.0),
    21: (0.0, -1.57512e-05, 2.21582e-06),
    22: (0.0, 4.71344e-05, -1.58201e-06),
    23: (0.0, 1.44685e-04, -4.1016e-06),
}  # fmt: skip


def rows(d5, d13, d19, d23):
    """Surfaces 1 to 27: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (60.0, 1.1, (2.00069, 25.46)),  # 1
        (36.809, 3.45, (1.72916, 54.68)),
        (144.561, 0.15, None),
        (35.266, 3.4, (1.59522, 67.74)),
        (141.357, d5, None),  # 5
        (78.673, 0.7, (1.883, 40.8)),
        (10.727, 3.41, None),
        (-41.048, 0.7, (1.883, 40.8)),
        (60.729, 0.82, None),
        (22.369, 1.76, (1.94595, 17.98)),  # 10
        (-148.96, 1.32, None),
        (-16.433, 0.7, (1.883, 40.8)),
        (-66.701, d13, None),
        (11.148, 2.83, (1.59201, 67.02)),
        (-25.795, 1.8, None),  # 15
        (0.0, 1.2, None),  # 16: stop
        (22.976, 0.7, (1.90366, 31.32)),
        (7.32, 2.87, (1.52249, 59.84)),
        (-16.185, d19, None),
        (88.719, 0.9, (1.52542, 55.78)),  # 20
        (13.985, 1.2, None),
        (-34.42, 1.0, (1.52542, 55.78)),
        (30.026, d23, None),
        (-44.861, 3.39, (1.58267, 46.42)),
        (-16.531, 12.64, None),  # 25
        (0.0, 2.66, (1.51633, 64.14)),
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
