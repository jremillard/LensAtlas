"""US9116335B2/example-5: zoom lens, 8 elements, 5.15 to 39.85 mm, f/3.07 to 7.05. RayOptics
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
STOP = 12

POSITIONS = {  # focal length, F-number, half field, d3, d9, d14, d16
    1: (5.15, 3.07, 32.45, 0.35, 12.33, 5.55, 2.88),
    2: (12.2, 3.77, 17.46, 4.73, 5.17, 7.2, 4.96),
    3: (39.85, 7.05, 5.55, 7.67, 0.4, 25.64, 2.2),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (-0.0331479, -1.01862e-04, 1.20706e-05, -7.9862e-07, 0.0, 0.0),
    9: (4.32897, 6.11365e-05, 1.21353e-05, -1.40008e-07, -4.54412e-08, 1.35595e-09),
    10: (-1.3306, 1.36298e-03, -9.758e-06, -1.11354e-05, 0.0, 0.0),
    13: (-0.00667609, -7.05452e-04, 2.25273e-04, 1.08719e-05, 6.84642e-06, -9.44432e-07),
    14: (-0.29801, 1.93189e-03, 3.72628e-04, 4.77425e-05, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d9, d14, d16):
    """Surfaces 1 to 18: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (13.359, 0.5, (1.92286, 18.9)),  # 1
        (10.149, 2.68, (1.788, 47.4)),
        (59.994, d3, None),
        (53.592, 0.3, (1.7725, 49.6)),
        (4.719, 2.42, None),  # 5
        (-11.137, 0.3, (1.7725, 49.6)),
        (19.262, 0.05, None),
        (9.131, 1.26, (1.6355, 23.9)),
        (-32.311, d9, None),
        (4.091, 1.36, (1.6935, 53.2)),  # 10
        (-21.689, 0.18, None),
        (0.0, 0.14, None),  # 12: stop
        (12.147, 0.31, (1.6355, 23.9)),
        (3.497, d14, None),
        (12.888, 1.58, (1.60311, 60.6)),  # 15
        (-2000.0, d16, None),
        (0.0, 1.0, (1.51633, 64.1)),
        (0.0, 2.02, None),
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
