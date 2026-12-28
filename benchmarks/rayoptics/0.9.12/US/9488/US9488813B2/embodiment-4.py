"""US9488813B2/embodiment-4: zoom lens, 20 elements, 1 to 2.716 mm, f/2.91 to 2.92. RayOptics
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
STOP = 11

POSITIONS = {  # focal length, F-number, half field, d5, d13, d21, d23, d30, d32, d34, d36
    1: (1.0, 2.91377, 16.7398, 0.016, 0.1233, 0.1598, 0.0649, 0.0638, 0.2508, 0.0139, 0.19366),
    2: (1.6481, 2.91433, 10.278, 0.517, 0.0533, 0.1161, 0.1085, 0.0333, 0.1197, 0.0584, 0.39905),
    3: (2.7156, 2.92488, 6.2222, 1.0418, 0.0229, 0.0139, 0.2107, 0.0564, 0.04, 0.1307, 0.415862),
}

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    14: (0.0, -1.30591e+00, 1.29373e+00, -6.997e+01, 8.53665e+02, -4.21043e+03),
}  # fmt: skip


def rows(d5, d13, d21, d23, d30, d32, d34, d36):
    """Surfaces 1 to 36: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (1.8753, 0.0335, (1.90366, 31.3)),  # 1
        (1.2699, 0.1012, (1.497, 81.6)),
        (17.9686, 0.0014, None),
        (1.4259, 0.0972, (1.497, 81.6)),
        (43.6045, d5, None),  # 5
        (80.1037, 0.0167, (1.63854, 55.4)),
        (0.6864, 0.0655, None),
        (-0.7155, 0.0167, (1.63854, 55.4)),
        (0.7539, 0.0405, (1.92286, 20.9)),
        (2.6196, 0.0306, None),  # 10
        (0.0, 0.0209, None),  # 11: stop
        (1.0229, 0.0295, (1.92286, 20.9)),
        (2.2888, d13, None),
        (3.8191, 0.048, (1.80139, 45.4)),
        (-0.9862, 0.0167, (1.92286, 20.9)),  # 15
        (-4.4767, 0.0028, None),
        (0.884, 0.0907, (1.59282, 68.6)),
        (-0.8154, 0.0014, None),
        (1.0493, 0.0803, (1.497, 81.6)),
        (-0.6897, 0.0167, (1.92286, 20.9)),  # 20
        (-1.9772, d21, None),
        (8.1955, 0.0153, (1.62041, 60.3)),
        (0.5159, d23, None),
        (6.7202, 0.0753, (1.92286, 20.9)),
        (-0.4545, 0.0153, (1.72825, 28.3)),  # 25
        (0.8269, 0.0318, None),
        (-4.8873, 0.0139, (1.90366, 31.3)),
        (1.3901, 0.044, None),
        (-1.0064, 0.0275, (2.001, 29.1)),
        (-0.6777, d30, None),  # 30
        (0.8369, 0.0881, (1.59349, 67)),
        (-0.723, d32, None),
        (-0.6564, 0.0181, (1.83481, 42.7)),
        (1.1134, d34, None),
        (0.7384, 0.0962, (1.762, 40.1)),  # 35
        (79.2713, d36, None),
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
