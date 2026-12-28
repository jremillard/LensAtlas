"""US11073741B2/example-1: zoom lens, 16 elements, 15.45 to 33.95 mm, f/2.91. RayOptics 0.9.12.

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

POSITIONS = {  # focal length, F-number, half field, d8, d13, d14, d17, d21, d30
    1: (15.45, 2.91, 54.47, 25.32, 8.24, 13.71, 1.6, 7.04, 14.0),
    2: (24.0, 2.91, 42.03, 7.72, 11.3, 5.42, 9.89, 1.27, 22.21),
    3: (33.95, 2.91, 32.51, 1.5, 7.4, 0.71, 14.61, -1.05, 32.15),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.30213e-06, -1.33976e-08, 4.25008e-11, -8.60253e-14, 1.03363e-16, -7.03702e-20, 2.16318e-23),
    2: (-0.981344, 4.49709e-07, -2.34544e-08, -1.05516e-10, 8.07443e-13, -2.78552e-15, 3.05128e-18, 0.0),
    3: (0.0, -9.01759e-06, -1.39642e-07, 1.23272e-09, -3.49283e-12, 3.62808e-15, 5.24953e-19, -2.43479e-21),
    4: (0.0, 6.34981e-06, -1.29871e-07, 1.6792e-09, -6.48374e-12, 1.50043e-14, -1.59777e-17, 0.0),
    27: (0.0, -8.04129e-05, 2.64851e-07, -1.06038e-09, 4.87911e-12, -8.56493e-15, -1.1788e-18, -3.10043e-23),
    28: (0.0, -6.00659e-05, 2.67376e-07, -7.05021e-10, 2.04492e-12, -2.97985e-15, 0.0, 0.0),
}  # fmt: skip


def rows(d8, d13, d14, d17, d21, d30):
    """Surfaces 1 to 30: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (3000.0, 2.85, (1.58313, 59.4)),  # 1
        (16.526, 10.57, None),
        (-809.327, 2.25, (1.854, 40.4)),
        (91.828, 5.56, None),
        (-53.256, 1.2, (1.59522, 67.7)),  # 5
        (68.528, 0.15, None),
        (43.587, 5.03, (1.85478, 24.8)),
        (-485.244, d8, None),
        (63.607, 2.67, (1.84666, 23.9)),
        (-1472.964, 0.15, None),  # 10
        (52.737, 1.0, (1.92286, 20.9)),
        (22.996, 5.41, (1.53172, 48.8)),
        (489.976, d13, None),
        (0.0, d14, None),  # 14: stop
        (27.733, 1.2, (2.00069, 25.5)),  # 15
        (19.641, 9.29, (1.53775, 74.7)),
        (-78.882, d17, None),
        (-67.558, 4.31, (1.92286, 20.9)),
        (-20.948, 0.77, (1.834, 37.2)),
        (136.126, 3.52, None),  # 20
        (0.0, d21, None),
        (30.487, 11.2, (1.497, 81.6)),
        (-50.182, 0.15, None),
        (40.928, 11.0, (1.497, 81.6)),
        (-25.8, 1.2, (2.0509, 26.9)),  # 25
        (208.835, 4.54, None),
        (-73.669, 2.1, (1.854, 40.4)),
        (-1000.0, 0.15, None),
        (216.036, 3.4, (1.92286, 20.9)),
        (-127.538, d30, None),  # 30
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
