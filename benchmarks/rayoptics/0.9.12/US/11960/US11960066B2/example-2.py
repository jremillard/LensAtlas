"""US11960066B2/example-2: zoom lens, 13 elements, 9.27 to 66 mm, f/2.92. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d5, d12, d20, d22, d24
    1: (9.27, 2.92, 41.18, 1.0, 21.37, 2.74, 3.59, 11.1),
    2: (25.02, 2.92, None, 15.88, 6.03, 7.09, 12.45, 9.23),
    3: (66.0, 2.92, None, 40.84, 3.87, 5.35, 21.01, 8.22),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -3.19336e-05, 2.75554e-08, 8.65981e-10, -4.45959e-11, 0.0),
    15: (0.0, -3.32402e-05, 2.70013e-07, -9.74804e-10, -4.38601e-11, 0.0),
    19: (0.0, -1.24687e-04, -1.46779e-08, -2.71966e-09, 7.08977e-11, -2.2143e-12),
    20: (0.0, 3.46001e-05, -4.17983e-07, 6.61896e-09, -8.28361e-11, -9.12824e-13),
    21: (0.0, -1.41421e-05, 1.31038e-07, 3.35676e-08, -5.80528e-10, -4.18368e-12),
    22: (0.0, -4.16982e-05, 9.65766e-07, 1.61197e-09, -2.42704e-10, 0.0),
    23: (0.0, -5.15783e-05, -8.15623e-08, 3.11409e-09, -2.21549e-11, 0.0),
    24: (0.0, -2.28395e-05, -8.86433e-08, 3.4475e-09, -2.40365e-11, 0.0),
}  # fmt: skip


def rows(d5, d12, d20, d22, d24):
    """Surfaces 1 to 24: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (83.118, 1.4, (1.84666, 23.8)),  # 1
        (56.427, 6.85, (1.497, 81.5)),
        (-1326.263, 0.2, None),
        (48.649, 5.26, (1.59349, 67)),
        (148.191, d5, None),  # 5
        (183.953, 0.8, (1.755, 52.3)),
        (11.681, 5.86, None),
        (-51.451, 0.8, (1.437, 95.1)),
        (13.472, 3.67, (2.00069, 25.5)),
        (34.94, 1.76, None),  # 10
        (-35.851, 0.9, (1.6935, 53.2)),
        (892.261, d12, None),
        (0.0, 1.0, None),  # 13: stop
        (18.698, 3.68, (1.59201, 67)),
        (-155.4, 2.76, None),  # 15
        (26.703, 5.55, (1.59349, 67)),
        (-12.422, 1.0, (1.74951, 35.3)),
        (18.379, 1.68, None),
        (14.044, 5.71, (1.61997, 63.9)),
        (-17.299, d20, None),  # 20
        (-87.154, 0.95, (1.6968, 55.5)),
        (13.514, d22, None),
        (66.645, 3.62, (1.8515, 40.8)),
        (-24.723, d24, None),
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
    out[f"bf_{position}"] = first_order(lens).bfl
    if angle:
        out[f"ih_{position}"] = chief_ray_height(lens)
print(json.dumps(out))
