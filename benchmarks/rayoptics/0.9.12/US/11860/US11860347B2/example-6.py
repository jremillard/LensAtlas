"""US11860347B2/example-6: zoom lens, 29 elements, 20 to 69.95 mm, f/2.8 to 2.94. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d16, d18, d27, d30
    1: (20.0, 2.8, 36.5, 0.2, 0.39, 53.0, 9.4),
    2: (33.17, 2.8, 24.05, 10.21, 13.83, 27.61, 11.35),
    3: (47.04, 2.8, 17.47, 15.89, 21.46, 15.35, 10.29),
    4: (59.71, 2.8, 13.92, 19.27, 26.0, 9.99, 7.73),
    5: (69.95, 2.94, 11.95, 21.28, 28.7, 8.0, 5.01),
}

ASPHERES = {  # surface: K, A4, A6, ... A16
    8: (1.29407, 2.31557e-07, -2.68991e-11, -2.81353e-14, 7.51929e-17, -1.34264e-19, 8.67842e-23, -1.59245e-26),
    19: (1.88395, -2.59795e-07, -1.00817e-10, -3.87431e-11, 3.92036e-13, -2.61941e-15, 8.97129e-18, -1.2133e-20),
}  # fmt: skip


def rows(d16, d18, d27, d30):
    """Surfaces 1 to 51: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (259.203, 3.2, (1.7725, 49.6)),  # 1
        (46.183, 17.31, None),
        (-125.889, 2.7, (1.76385, 48.5)),
        (122.608, 0.2, None),
        (92.639, 4.65, (1.92286, 20.9)),  # 5
        (206.629, 5.42, None),
        (-740.154, 5.02, (1.62041, 60.3)),
        (-157.499, 8.68, None),
        (-23818.551, 10.66, (1.497, 81.5)),
        (-58.538, 2.5, (1.7888, 28.4)),  # 10
        (-99.639, 0.2, None),
        (113.508, 2.5, (1.738, 32.3)),
        (60.437, 16.88, (1.497, 81.5)),
        (-92.951, 6.0, None),
        (114.537, 3.81, (1.53775, 74.7)),  # 15
        (239.811, d16, None),
        (104.114, 5.52, (1.76385, 48.5)),
        (-553.864, d18, None),
        (56.194, 1.2, (1.883, 40.8)),
        (21.027, 6.89, None),  # 20
        (-52.667, 3.16, (1.84666, 23.8)),
        (-27.535, 0.7, (1.7725, 49.6)),
        (-53.152, 2.02, None),
        (-28.45, 0.7, (1.72916, 54.7)),
        (-2270.665, 0.16, None),  # 25
        (69.298, 4.0, (1.65412, 39.7)),
        (-69.049, d27, None),
        (-38.178, 0.9, (1.6516, 58.5)),
        (-293.232, 2.18, (1.8081, 22.8)),
        (-129.854, d30, None),  # 30
        (0.0, 1.3, None),  # 31: stop
        (197.392, 4.57, (1.883, 40.8)),
        (-68.628, 0.2, None),
        (-2479.117, 2.45, (1.603, 65.4)),
        (-149.668, 0.2, None),  # 35
        (793.209, 3.77, (1.497, 81.5)),
        (-72.013, 1.2, (2.001, 29.1)),
        (-678.065, 0.2, None),
        (61.617, 8.61, (1.69895, 30.1)),
        (-46.25, 1.1, (2.001, 29.1)),  # 40
        (181.075, 38.0, None),
        (79.448, 6.31, (1.6935, 50.8)),
        (-73.361, 5.0, None),
        (39.471, 7.91, (1.43875, 94.9)),
        (-47.213, 1.0, (2.00069, 25.5)),  # 45
        (43.158, 3.79, None),
        (89.391, 5.23, (1.8081, 22.8)),
        (-66.694, 1.0, (1.883, 40.8)),
        (-382.681, 0.2, None),
        (21.802, 2.37, (1.43875, 94.7)),  # 50
        (21.427, 48.45, None),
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
