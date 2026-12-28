"""US12574644B2/example-8: zoom lens, 16 elements, 20.71 to 67.56 mm, f/4.12. RayOptics 0.9.12.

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
    1: (20.71, 4.12, 43.905, 0.8, 18.34, 5.97, 3.44, 4.96, 14.51),
    2: (36.05, 4.12, 30.96, 13.41, 8.53, 2.77, 2.77, 8.83, 23.95),
    3: (67.56, 4.12, 17.745, 32.6, 2.0, 1.0, 2.3, 11.07, 39.01),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10
    6: (0.0, 3.45711e-05, -2.90267e-07, 1.2101e-09, -2.89546e-12),
    7: (0.0, 1.82987e-05, -3.14005e-07, 1.2014e-09, -3.43951e-12),
    13: (0.0, 9.979e-07, 2.32833e-08, 4.07896e-10, 0.0),
    14: (0.0, 1.00265e-05, 3.82113e-08, 4.3399e-10, 7.09846e-13),
    21: (0.0, -1.99923e-05, 1.43766e-08, -8.84773e-11, 0.0),
    22: (0.0, 2.9736e-05, -5.24644e-08, -2.28818e-11, 0.0),
    25: (0.0, 5.12601e-06, -6.942e-08, 8.91091e-11, 0.0),
    26: (0.0, 2.56539e-06, -1.42392e-08, 7.41628e-11, 0.0),
}  # fmt: skip


def rows(d3, d11, d14, d22, d26, d30):
    """Surfaces 1 to 31: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (64.762, 1.7, (1.94595, 18)),  # 1
        (55.331, 7.5, (1.59282, 68.6)),
        (760.618, d3, None),
        (183.794, 1.3, (1.7725, 49.6)),
        (14.722, 8.42, None),  # 5
        (-47.619, 1.3, (1.85155, 40.1)),
        (-704.225, 0.2, None),
        (86.286, 3.96, (1.85478, 24.8)),
        (-45.02, 1.49, None),
        (-23.082, 1.0, (1.59282, 68.6)),  # 10
        (-65.076, d11, None),
        (0.0, 1.5, None),  # 12: stop
        (28.485, 3.87, (1.6935, 53.2)),
        (105.907, d14, None),
        (23.941, 1.39, (1.95375, 32.3)),  # 15
        (14.925, 5.5, (1.497, 81.6)),
        (-1850.404, 4.88, None),
        (-106.096, 2.64, (1.60342, 38)),
        (-27.492, 1.0, (1.85451, 25.2)),
        (-82.109, 0.3, None),  # 20
        (42.022, 5.9, (1.497, 81.5)),
        (-20.182, d22, None),
        (-46.07, 1.8, (1.94595, 18)),
        (-31.379, 1.16, None),
        (-44.196, 1.0, (1.77002, 49.4)),  # 25
        (43.227, d26, None),
        (431.39, 2.45, (1.59349, 67)),
        (-76.074, 5.76, None),
        (-30.895, 1.0, (1.72047, 34.7)),
        (-64.954, d30, None),  # 30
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
