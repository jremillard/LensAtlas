"""US11221463B2/example-12: zoom lens, 13 elements, 8.16 to 25.29 mm, f/4.08. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d7, d9, d19
    1: (8.16, 4.08, 57.865, 24.72, 26.17, 1.0),
    2: (14.37, 4.08, None, 7.28, 14.79, 14.65),
    3: (25.29, 4.08, None, 0.3, 5.35, 37.3),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, -4.17562e-05, 5.0506e-08, -1.43082e-14, -2.77994e-13, 0.0),
    4: (-0.806, -8.72078e-05, 7.4951e-08, -1.05384e-10, -6.10678e-13, -3e-17),
    8: (0.0, -1.01247e-05, 4.96396e-08, 0.0, 0.0, 0.0),
    9: (0.0, -1.4548e-07, 9.2358e-08, 0.0, 0.0, 0.0),
    11: (0.0, -1.68944e-05, 1.11512e-08, -9.4858e-11, 0.0, 0.0),
    12: (0.0, 2.56298e-05, 2.06034e-09, 1.57289e-12, 0.0, 0.0),
    20: (0.0, 1.31551e-05, -1.80123e-08, 0.0, 0.0, 0.0),
    21: (0.0, 4.82435e-05, -7.82303e-08, 0.0, 0.0, 0.0),
}  # fmt: skip


def rows(d7, d9, d19):
    """Surfaces 1 to 23: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.605, 2.4, (1.7725, 49.6)),  # 1
        (17.301, 4.6, None),
        (22.128, 2.5, (1.7432, 49.34)),
        (11.67, 11.73, None),
        (-21.896, 1.8, (1.437, 95.1)),  # 5
        (-378.606, 5.31, (1.90043, 37.37)),
        (-39.979, d7, None),
        (18.418, 1.81, (1.55332, 71.68)),
        (23.267, d9, None),
        (0.0, 1.3, None),  # 10: stop
        (14.287, 6.52, (1.497, 81.54)),
        (-57.203, 2.46, None),
        (53.169, 2.02, (1.437, 95.1)),
        (263.283, 1.0, (1.816, 46.62)),
        (21.983, 1.32, None),  # 15
        (24.381, 4.94, (1.497, 81.61)),
        (-11.089, 0.9, (1.816, 46.62)),
        (15.047, 4.68, (1.54072, 47.23)),
        (-17.884, d19, None),
        (59.389, 4.8, (1.4971, 81.56)),  # 20
        (-25.563, 1.0, None),
        (-38.631, 1.5, (2.001, 29.13)),
        (-113.853, 15.46, None),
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
