"""US10185131B2/example-12: zoom lens, 7 elements, 14.07 to 36.2 mm, f/3.63 to 5.78. RayOptics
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
STOP = 9

POSITIONS = {  # focal length, F-number, half field, d6, d12, d14
    1: (14.07, 3.63, 41.525, 16.06, 15.45, 2.17),
    2: (16.45, 4.6, None, 11.04, 16.41, 2.55),
    3: (36.2, 5.78, None, 0.7, 12.39, 20.23),
}

ASPHERES = {  # surface: K, A4, A6
    4: (0.0, 8.47912e-06, -1.12132e-07),
    7: (0.0, -3.30283e-05, -9.72677e-07),
    8: (0.225, 8.11974e-05, -3.81815e-07),
    12: (0.0, 2.93225e-05, 3.85869e-08),
    13: (0.0, -2.03079e-04, -1.12783e-06),
    14: (0.0, -1.27285e-04, 0.0),
}  # fmt: skip


def rows(d6, d12, d14):
    """Surfaces 1 to 16: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (27.094, 0.9, (1.83481, 42.71)),  # 1
        (11.068, 6.31, None),
        (99.417, 0.8, (1.6935, 53.21)),
        (26.511, 0.3, None),
        (14.608, 2.06, (1.84666, 23.78)),  # 5
        (23.879, d6, None),
        (16.593, 2.35, (1.7432, 49.34)),
        (-87.839, 1.0, None),
        (0.0, 1.0, None),  # 9: stop
        (-145.11, 0.5, (1.90366, 31.32)),  # 10
        (14.609, 6.0, (1.497, 81.61)),
        (-10.567, d12, None),
        (-18.965, 1.0, (1.497, 81.61)),
        (76.293, d14, None),
        (0.0, 2.6, (1.51633, 64.14)),  # 15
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
