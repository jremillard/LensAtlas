"""US12061324B2/example-4: zoom lens, 19 elements, 24.72 to 194.001 mm, f/4.12 to 7.75. RayOptics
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
STOP = 15

POSITIONS = {  # focal length, F-number, half field, d6, d14, d22, d28, d31, d35
    1: (24.72, 4.12, 42.989, 1.982, 19.455, 13.005, 4.951, 9.993, 11.865761),
    2: (50.0, 5.578, None, 18.089, 11.059, 6.692, 4.074, 17.182, 21.704871),
    3: (194.001, 7.747, None, 56.429, 1.14, 1.483, 1.9, 24.566, 38.744632),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    28: (0.0, 2.96e-05, -1.43e-07, 1.92e-09, -1.38e-11, 3.3122e-14),
    31: (0.0, -5.38e-06, 1.47e-07, -2.09e-09, 1.45e-11, -3.5486e-14),
    33: (0.0, -2.59e-06, -1.89e-08, 8.54e-11, -2.37e-13, 0.0),
}  # fmt: skip


def rows(d6, d14, d22, d28, d31, d35):
    """Surfaces 1 to 35: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (185.3967, 1.7, (1.90366, 31.27)),  # 1
        (76.4658, 0.861, None),
        (79.2648, 6.196, (1.59319, 67.9)),
        (-565.1192, 0.1, None),
        (63.4542, 5.498, (1.59319, 67.9)),  # 5
        (434.752, d6, None),
        (203.0144, 1.1, (1.90265, 35.72)),
        (19.0695, 5.142, None),
        (-53.0168, 1.0, (1.755, 52.33)),
        (58.983, 0.511, None),  # 10
        (37.1672, 3.158, (1.92286, 20.88)),
        (-70.2226, 0.694, None),
        (-33.5789, 0.903, (1.816, 46.59)),
        (-1345.0135, d14, None),
        (0.0, 2.0, None),  # 15: stop
        (40.4485, 2.345, (1.90265, 35.72)),
        (-316.9876, 0.605, None),
        (35.7084, 1.0, (2.001, 29.12)),
        (20.4929, 3.549, (1.57957, 53.74)),
        (-74.8633, 1.41, None),  # 20
        (-37.1621, 1.047, (1.95375, 32.33)),
        (-418.7741, d22, None),
        (37.795, 4.737, (1.83481, 42.73)),
        (-37.795, 1.004, (1.90366, 31.27)),
        (-353.8092, 0.1, None),  # 25
        (31.0587, 3.102, (1.95375, 32.33)),
        (15.3554, 8.795, (1.4971, 81.49)),
        (-42.9035, d28, None),
        (474.2451, 3.208, (1.84666, 23.8)),
        (-34.6812, 1.002, (1.85135, 40.13)),  # 30
        (31.3806, d31, None),
        (-17.6975, 1.4, (1.68348, 54.8)),
        (-23.2609, 0.1, None),
        (1014.6406, 2.7385, (1.68376, 37.57)),
        (-99.7136, d35, None),  # 35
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
