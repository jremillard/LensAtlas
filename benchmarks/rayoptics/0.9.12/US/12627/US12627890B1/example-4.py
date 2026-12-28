"""US12627890B1/example-4: zoom lens, 20 elements, 24.72 to 67.9 mm, f/2.91. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d5, d14, d20, d29, d31, d33, d38
    1: (24.72, 2.91, 41.18, 0.8, 16.48, 8.37, 4.76, 7.22, 4.3, 0.012817),
    2: (41.46, 2.91, 27.56, 15.67, 7.18, 4.24, 3.76, 8.51, 14.75, 0.022963),
    3: (67.9, 2.91, 17.675, 28.87, 1.54, 1.98, 2.12, 13.4, 26.83, -0.005986),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    8: (0.0, -5.14944e-06, 4.60809e-08, -2.89959e-10, 9.30686e-13, -1.60526e-15, 1.65686e-18),
    9: (0.0, -5.17976e-06, 4.12989e-08, -2.25658e-10, 4.58861e-13, 0.0, 0.0),
    16: (0.0, -3.1333e-06, -7.34511e-09, 1.28659e-11, -1.01547e-13, 0.0, 0.0),
    28: (0.0, -1.46138e-05, -2.52878e-09, -4.34645e-12, 0.0, 0.0, 0.0),
    29: (0.0, 1.15716e-05, -3.47243e-08, 6.88354e-11, -1.46572e-13, 0.0, 0.0),
    30: (0.0, 9.06943e-06, -1.21442e-08, -3.81611e-11, 4.34214e-14, 0.0, 0.0),
    31: (0.0, 7.537e-06, 1.15392e-08, -8.24959e-11, -1.74804e-13, 0.0, 0.0),
    32: (0.0, 4.16599e-06, -3.88365e-09, 2.4632e-11, -4.90978e-14, 0.0, 0.0),
}  # fmt: skip


def rows(d5, d14, d20, d29, d31, d33, d38):
    """Surfaces 1 to 38: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (472.0, 2.1, (1.86966, 20)),  # 1
        (193.776, 4.97, (1.618, 63.4)),
        (-700.198, 0.25, None),
        (56.29, 5.6, (1.76385, 48.5)),
        (119.15, d5, None),  # 5
        (63.19, 1.35, (1.72916, 54.7)),
        (17.636, 8.8, None),
        (306.998, 1.0, (1.77002, 49.4)),
        (53.285, 2.32, None),
        (-142.616, 0.95, (1.63854, 55.4)),  # 10
        (23.272, 4.15, (2.00069, 25.5)),
        (131.284, 4.28, None),
        (-29.707, 0.9, (1.618, 63.4)),
        (-42.228, d14, None),
        (0.0, 0.71, None),  # 15: stop
        (39.77, 2.95, (1.85108, 40.1)),
        (200.0, 0.2, None),
        (49.057, 4.2, (1.437, 95.1)),
        (-78.843, 0.9, (1.7725, 49.6)),
        (105.182, d20, None),  # 20
        (0.0, -1.1, None),
        (29.509, 0.9, (2.001, 29.1)),
        (18.62, 8.1, (1.497, 81.6)),
        (-63.752, 0.2, None),
        (-152.92, 4.17, (1.437, 95.1)),  # 25
        (-26.513, 0.9, (1.8061, 33.3)),
        (70.0, 0.3, None),
        (34.667, 7.26, (1.85108, 40.1)),
        (-28.064, d29, None),
        (116.671, 0.9, (1.85155, 40.1)),  # 30
        (25.211, d31, None),
        (43.858, 2.93, (1.61875, 63.7)),
        (90.456, d33, None),
        (-795.908, 4.18, (1.94595, 18)),
        (-50.24, 2.7, None),  # 35
        (-36.09, 1.2, (1.91082, 35.2)),
        (-1674.853, 15.82, None),
        (0.0, d38, None),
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
