"""US11768361B2/example-5: zoom lens, 19 elements, 25.95 to 200 mm, f/4.5 to 7.1. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d5, d13, d22, d24, d31, d34
    1: (25.95, 4.5, 36.21, 1.33, 23.91, 2.66, 12.15, 6.52, 31.56),
    2: (83.22, 5.8, 14.57, 33.26, 7.79, 2.98, 5.31, 8.67, 58.54),
    3: (200.0, 7.1, 6.17, 58.29, 2.35, 3.66, 2.57, 5.19, 75.59),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    25: (0.0, -1.4412e-05, -1.72139e-07, 6.29388e-10, -6.67987e-12, 2.15798e-14),
    26: (0.0, 5.28509e-06, -1.70632e-07, 4.72211e-10, -4.49686e-12, 1.50425e-14),
}  # fmt: skip


def rows(d5, d13, d22, d24, d31, d34):
    """Surfaces 1 to 34: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (130.814, 1.85, (1.85025, 30.1)),  # 1
        (69.416, 7.99, (1.497, 81.5)),
        (-2086.59, 0.15, None),
        (68.855, 6.3, (1.603, 65.4)),
        (516.189, d5, None),  # 5
        (159.304, 1.28, (1.8515, 40.8)),
        (21.523, 4.83, None),
        (-54.834, 1.09, (1.834, 37.2)),
        (51.882, 1.38, None),
        (46.488, 3.9, (1.92286, 18.9)),  # 10
        (-63.719, 1.01, None),
        (-32.6, 1.03, (1.755, 52.3)),
        (2153.054, d13, None),
        (0.0, 0.35, None),  # 14: stop
        (29.82, 4.02, (1.762, 40.1)),  # 15
        (452.957, 0.15, None),
        (22.394, 3.98, (1.58267, 46.4)),
        (110.222, 0.82, (1.95375, 32.3)),
        (22.609, 2.05, None),
        (32.771, 0.8, (2.001, 29.1)),  # 20
        (17.525, 3.72, (1.72, 42)),
        (-66.125, d22, None),
        (-29.267, 0.8, (2.001, 29.1)),
        (-107.672, d24, None),
        (51.345, 2.15, (1.56883, 56.4)),  # 25
        (94.496, 1.57, None),
        (-118.928, 1.25, (1.90366, 31.3)),
        (112.336, 6.26, (1.59522, 67.7)),
        (-29.733, 0.15, None),
        (43.123, 5.33, (1.497, 81.5)),  # 30
        (-59.141, d31, None),
        (472.486, 3.56, (1.7552, 27.5)),
        (-44.196, 1.1, (1.713, 53.9)),
        (30.61, d34, None),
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
