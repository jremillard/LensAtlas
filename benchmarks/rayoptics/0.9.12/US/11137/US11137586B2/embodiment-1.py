"""US11137586B2/embodiment-1: zoom lens, 29 elements, 8.5 to 1020 mm, f/1.75 to 5.3. RayOptics
0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 31

POSITIONS = {  # focal length, F-number, half field, d12, d19, d25, d30
    1: (8.5, 1.75, 32.91, 3.47, 289.33, 4.21, 2.99),
    2: (100.0, 1.75, 3.15, 154.53, 96.93, 10.31, 38.24),
    3: (1020.0, 5.3, 0.31, 194.08, 2.0, 4.5, 99.42),
}

ASPHERES = {  # surface: K, A3, A4, ... A16
    13: (1.99852, 2.74335e-07, 1.15677e-06, 9.95673e-08, -2.75064e-08, 4.02226e-09, -3.06848e-10, 6.12079e-12, 9.10515e-13, -8.52506e-14, 3.28486e-15, -6.85632e-17, 1.35261e-18, -3.84859e-20, 5.544e-22),
    21: (12.1093, -2.90901e-08, 2.82183e-07, 1.58196e-09, -5.59441e-11, 1.1062e-12, -2.00796e-14, -1.5073e-15, 9.78964e-17, 5.86871e-20, -6.30815e-20, 1.04584e-22, 1.70834e-23, 1.44467e-25, -4.73901e-27),
    30: (-223.4, 1.70768e-07, 2.77687e-07, -5.73181e-09, 4.69555e-10, -1.3623e-11, 1.39733e-13, 7.92918e-15, -2.98156e-16, -8.14405e-18, 4.58582e-19, 2.06016e-21, -2.25443e-22, -8.57551e-25, 5.80568e-26),
}  # fmt: skip


def rows(d12, d19, d25, d30):
    """Surfaces 1 to 56: radius (0 is flat), thickness, (index, Abbe number)."""
    return [
        (-2942.18811, 6.0, (1.83481, 42.74)),  # 1
        (335.45859, 1.8, None),
        (335.06633, 23.70767, (1.43387, 95.1)),
        (-1057.92901, 0.2, None),
        (525.29863, 14.68252, (1.43387, 95.1)),  # 5
        (-2449.90453, 25.25075, None),
        (377.04224, 20.53079, (1.43387, 95.1)),
        (-1365.49684, 0.25, None),
        (306.95406, 16.1562, (1.43387, 95.1)),
        (1716.23164, 1.49946, None),  # 10
        (188.24393, 16.19337, (1.43875, 94.66)),
        (408.07756, d12, None),
        (-532.82374, 2.2, (2.0033, 28.27)),
        (38.13165, 11.72245, None),
        (-44.54614, 1.45, (1.743198, 49.34)),  # 15
        (72.56546, 9.77415, (1.89286, 20.36)),
        (-46.48441, 1.62858, None),
        (-41.75805, 2.0, (1.882997, 40.76)),
        (-152.60813, d19, None),
        (152.33559, 11.4926, (1.729157, 54.68)),  # 20
        (-265.7145, 6.6191, None),
        (139.88768, 13.50202, (1.43875, 94.66)),
        (-246.30392, 0.49825, None),
        (264.0941, 2.6, (1.85478, 24.8)),
        (97.10593, d25, None),  # 25
        (86.50601, 15.38886, (1.496999, 81.54)),
        (-236.96933, 0.5, None),
        (415.87662, 2.5, (1.805181, 25.42)),
        (139.36202, 7.84908, (1.603112, 60.64)),
        (-764.20052, d30, None),  # 30
        (0.0, 5.45833, None),  # 31: stop
        (-100.58829, 1.4, (1.882997, 40.76)),
        (50.28488, 1.36347, None),
        (40.81657, 3.59528, (1.92286, 18.9)),
        (96.04198, 4.18687, None),  # 35
        (-79.86582, 1.7, (1.804, 46.53)),
        (-114.43939, 7.69473, None),
        (447.23261, 1.5, (1.804, 46.53)),
        (36.26082, 4.29014, (1.84666, 23.87)),
        (154.67305, 4.70815, None),  # 40
        (-40.89612, 1.5, (1.8919, 37.13)),
        (100.53116, 8.12196, (1.51633, 64.14)),
        (-29.81855, 12.96157, None),
        (95.10916, 5.83122, (1.517417, 52.43)),
        (-65.82347, 1.39999, None),  # 45
        (-142.70016, 1.5, (1.882997, 40.76)),
        (37.95063, 7.64407, (1.48749, 70.23)),
        (-86.0978, 0.2, None),
        (111.79843, 7.62511, (1.517417, 52.43)),
        (-35.37773, 1.5, (1.882997, 40.76)),  # 50
        (-107.94732, 0.2, None),
        (90.09429, 7.67048, (1.539956, 59.46)),
        (-53.74072, 10.0, None),
        (0.0, 33.0, (1.60859, 46.44)),
        (0.0, 13.2, (1.51633, 64.15)),  # 55
        (0.0, 13.3, None),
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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
