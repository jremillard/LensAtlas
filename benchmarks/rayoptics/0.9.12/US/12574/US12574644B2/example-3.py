"""US12574644B2/example-3: zoom lens, 16 elements, 24.72 to 62.74 mm, f/4.42 to 4.46. RayOptics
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
STOP = 12  # not given in the patent

POSITIONS = {  # focal length, F-number, half field, d3, d11, d14, d22, d26, d30
    1: (24.72, 4.42, 39.38, 1.49, 11.38, 8.45, 2.88, 7.08, 20.67),
    2: (38.44, 4.01, 29.355, 17.28, 5.61, 5.37, 3.0, 9.0, 29.03),
    3: (62.74, 4.46, 19.02, 35.13, 1.92, 3.28, 2.68, 8.9, 46.62),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    6: (0.0, -2.02235e-06, -1.26698e-07, 3.27566e-10, -6.57437e-13, 3.59543e-15),
    7: (0.0, -1.03112e-05, -1.74132e-07, 9.54366e-10, -6.45069e-12, 2.82181e-14),
    13: (0.0, 4.18805e-06, 5.78188e-08, -4.30261e-10, 3.52438e-12, 0.0),
    14: (0.0, 1.45249e-05, 1.01004e-07, -7.06082e-10, 4.89981e-12, 0.0),
    21: (0.0, -2.15711e-05, 3.3796e-08, 1.30507e-10, -2.86132e-12, 1.50502e-14),
    22: (0.0, 3.13199e-05, 3.43701e-08, -1.37924e-10, -1.52635e-12, 1.1924e-14),
    25: (0.0, 1.4217e-05, -4.48626e-08, -4.31178e-10, 0.0, 0.0),
    26: (0.0, 1.3266e-05, -3.94819e-08, -2.41699e-10, 0.0, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (106.644, 1.26, (1.92286, 20.9)),  # 1
        (84.093, 6.26, (1.59282, 68.6)),
        (-38481.902, d3, None),
        (53.441, 1.3, (1.7725, 49.6)),
        (14.888, 8.96, None),  # 5
        (-78.144, 1.54, (1.76802, 49.2)),
        (115.746, 0.2, None),
        (38.92, 5.24, (1.85478, 24.8)),
        (-173.218, 2.68, None),
        (-30.433, 1.39, (1.59282, 68.6)),  # 10
        (571.595, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (30.686, 2.41, (1.6935, 53.2)),
        (58.89, d14, None),
        (20.501, 0.9, (1.95375, 32.3)),  # 15
        (15.719, 5.87, (1.497, 81.6)),
        (-645.614, 2.38, None),
        (-82.826, 2.97, (1.60342, 38)),
        (-24.735, 1.0, (1.85451, 25.2)),
        (-64.612, 0.2, None),  # 20
        (34.133, 6.2, (1.497, 81.5)),
        (-22.071, d22, None),
        (-37.014, 1.8, (1.94595, 18)),
        (-29.31, 1.1, None),
        (-53.211, 1.0, (1.76802, 49.2)),  # 25
        (45.672, d26, None),
        (73.114, 1.78, (1.59349, 67)),
        (175.162, 5.14, None),
        (-20.549, 1.0, (1.8042, 46.5)),
        (-29.53, d30, None),  # 30
        (0.0, 0.0, None),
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
