"""US10670832B2/data-4: zoom lens, 18 elements, 24.72 to 101.84 mm, f/4.12. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 14

POSITIONS = {  # focal length, F-number, half field, d5, d13, d27, d29, d31, d33
    1: (24.72, 4.12, 41.19, 0.7, 21.6, 1.4, 11.31, 0.8, 18.61),
    2: (49.56, 4.12, 23.59, 14.98, 9.79, 2.83, 9.88, 12.98, 21.13),
    3: (101.84, 4.12, 11.99, 33.92, 2.38, 1.4, 11.31, 16.63, 32.79),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    8: (0.0, 5.44309e-06, -7.81877e-08, 4.09833e-10, -3.15614e-12, 1.13264e-14),
    9: (0.0, -7.87376e-06, -6.58579e-08, 0.0, 0.0, 0.0),
    26: (0.0, -3.16553e-05, 1.40135e-08, -8.75482e-10, 2.78385e-12, 0.0),
    27: (0.0, 1.2765e-05, -5.00772e-08, -4.02706e-10, 5.82883e-13, 0.0),
    30: (0.0, -1.0203e-04, 2.87476e-07, -6.77352e-10, -6.14238e-12, 2.82175e-14),
    31: (0.0, -9.26945e-05, 4.17996e-07, -1.82148e-09, 4.35626e-12, -4.04031e-15),
}  # fmt: skip


def rows(d5, d13, d27, d29, d31, d33):
    """Surfaces 1 to 33: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (247.511, 1.8, (1.8081, 22.8)),  # 1
        (91.971, 6.53, (1.72916, 54.7)),
        (6789.826, 0.15, None),
        (49.729, 6.97, (1.72916, 54.7)),
        (125.781, d5, None),  # 5
        (67.165, 1.25, (1.95375, 32.3)),
        (15.126, 8.3, None),
        (-34.796, 1.1, (1.58313, 59.4)),
        (76.645, 0.15, None),
        (41.877, 5.12, (1.8081, 22.8)),  # 10
        (-38.453, 0.88, None),
        (-25.711, 1.0, (1.804, 46.6)),
        (-84.353, d13, None),
        (0.0, 0.3, None),  # 14: stop
        (48.681, 2.23, (1.91082, 35.3)),  # 15
        (-877.673, 0.15, None),
        (20.643, 1.0, (1.95375, 32.3)),
        (12.996, 6.97, (1.59522, 67.7)),
        (-857.036, 1.33, None),
        (-169.496, 0.8, (1.74951, 35.3)),  # 20
        (15.672, 2.8, (2.00069, 25.5)),
        (29.419, 3.79, None),
        (77.23, 0.75, (1.78472, 25.7)),
        (18.773, 3.61, (1.497, 81.5)),
        (-856.795, 0.15, None),  # 25
        (23.865, 6.85, (1.58313, 59.4)),
        (-24.974, d27, None),
        (163.393, 0.75, (1.72916, 54.7)),
        (23.58, d29, None),
        (-47.372, 1.5, (1.76802, 49.2)),  # 30
        (-615.292, d31, None),
        (-73.877, 4.74, (1.804, 46.6)),
        (-32.318, d33, None),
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
