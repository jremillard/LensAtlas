"""US8018659B2/example-20: zoom lens, 12 elements, 6.051 to 29.96 mm, f/3.06 to 5.9. RayOptics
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
STOP = 13

POSITIONS = {  # focal length, F-number, half field, d7, d12, d13, d18, d20
    1: (6.05138, 3.0564, 36.4, 0.59933, 9.92451, 9.36966, 2.93283, 5.22409),
    2: (13.53442, 4.1881, 16.0, 5.3272, 5.20083, 5.00255, 7.34773, 5.17494),
    3: (29.95981, 5.9, 7.2, 9.12347, 1.40034, 1.20007, 14.82672, 1.49982),
}

ASPHERES = {  # surface: K, A4, A6, A8
    5: (0.0654, -1.7912e-05, -8.4099e-08, -2.2301e-08),
    6: (-0.001, -5.2983e-05, -1.1913e-06, 2.5781e-08),
    7: (-0.0517, 5.631e-05, 8.1948e-08, -3.8424e-08),
    9: (-0.9593, 1.3082e-04, 4.2714e-06, 2.1363e-07),
    14: (-0.6103, -9.263e-05, 5.1937e-06, 1.9358e-08),
    15: (-0.2133, 8.016e-05, 7.8952e-06, -7.1791e-08),
    19: (0.0476, -2.627e-04, 1.9142e-05, -7.7815e-07),
    21: (0.2918, 2.2001e-04, -3.3663e-05, 1.1928e-06),
}  # fmt: skip


def rows(d7, d12, d13, d18, d20):
    """Surfaces 1 to 25: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (33.4776, 1.0, (2.14352, 17.77)),  # 1
        (12.9936, 2.8, None),
        (0.0, 10.8, (1.8061, 40.92)),
        (0.0, 0.2, None),
        (19.2816, 2.8, (1.883, 40.76)),  # 5
        (-16.7752, 0.1, (1.63494, 23.22)),
        (-35.6383, d7, None),
        (75.4657, 0.5, (1.83481, 42.71)),
        (10.5985, 1.5, None),
        (-13.74, 0.5, (1.8061, 40.92)),  # 10
        (13.1537, 1.4, (1.94595, 17.98)),
        (-116.2215, d12, None),
        (0.0, d13, None),  # 13: stop
        (7.9152, 2.5, (1.83481, 42.71)),
        (-30.6505, 0.15, None),  # 15
        (9.7769, 1.6, (1.6968, 55.53)),
        (-92.2177, 0.5, (2.00069, 25.46)),
        (5.4154, d18, None),
        (10.1327, 1.6, (1.5254, 56.25)),
        (60.0607, d20, None),  # 20
        (-14.7118, 0.6, (2.14352, 17.77)),
        (32.3991, 2.2, (1.48749, 70.23)),
        (-7.4149, 0.6, None),
        (0.0, 0.8, (1.51633, 64.14)),
        (0.0, 0.8, None),  # 25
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
