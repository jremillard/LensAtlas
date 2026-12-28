"""US10481367B2/embodiment-2: miniature camera lens, 7 elements, 3.941 mm, f/2.05. RayOptics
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
STOP = 1
EPD = 3.941 / 2.05
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.911, 0.18, (1.7225, 29.23)),
    (2.325, 0.102, None),
    (2.973, 0.539, (1.5445, 55.99)),
    (-11.764, 0.03, None),  # 5
    (9.379, 0.247, (1.8052, 25.46)),
    (6.973, 0.394, None),
    (13.212, 0.533, (1.6713, 19.24)),
    (4.634, 0.355, None),
    (-11.944, 1.049, (1.535218, 56.12)),  # 10
    (-1.116, 0.02, None),
    (7.514, 0.57, (1.5352, 56.12)),
    (4.725, 0.1, None),
    (6.157, 0.453, (1.5352, 56.12)),
    (1.257, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.1103, -2.1091e-02, -8.3987e-03, 6.5527e-04, 3.2902e-03, -1.7712e-03, -1.6534e-03, 0.0),
    3: (-0.85581, -6.7137e-03, -2.9309e-03, 1.4368e-02, 5.9103e-03, -9.5667e-03, 9.2803e-03, 0.0),
    4: (-6.2326, -1.2777e-02, -1.1088e-02, -1.4901e-02, 2.5547e-03, 1.0301e-02, -1.1159e-02, 0.0),
    5: (118.7, -7.0018e-02, -7.9327e-03, -1.1735e-02, 5.3768e-04, 1.1429e-03, -5.0163e-03, 2.8103e-04),
    6: (0.0, -1.7444e-03, 4.225e-03, 4.0435e-03, -7.3784e-03, -1.8082e-03, 4.7522e-04, 9.9574e-04),
    7: (0.0, -6.9143e-03, 6.1516e-03, 7.8891e-04, -1.772e-03, -3.8482e-03, 1.217e-04, 3.5155e-04),
    8: (-62.003, -1.1097e-01, -1.0396e-02, -7.851e-03, 8.9779e-03, 6.0937e-03, 2.6881e-04, -1.9068e-03),
    9: (8.0941, -7.5403e-02, -5.3128e-03, -7.0477e-04, -5.713e-04, 4.853e-04, 0.0, 0.0),
    10: (28.159, -2.3028e-03, 1.3575e-02, -8.7519e-03, 5.3739e-05, 5.6591e-04, 0.0, 0.0),
    11: (-2.9382, -6.5657e-02, 2.0471e-02, -2.1675e-03, 4.287e-04, 0.0, 0.0, 0.0),
    12: (7.9039, -2.0445e-02, 1.5973e-03, -5.2012e-06, -5.3092e-05, 0.0, 0.0, 0.0),
    13: (-1.2143, -2.0529e-03, -4.8544e-05, -2.2782e-07, -1.9311e-07, 0.0, 0.0, 0.0),
    14: (0.24654, 5.3517e-04, -2.131e-04, -9.1478e-06, 2.3658e-06, 0.0, 0.0, 0.0),
    15: (-5.0953, -1.0181e-02, 1.9301e-03, -2.1622e-04, 7.6342e-06, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
