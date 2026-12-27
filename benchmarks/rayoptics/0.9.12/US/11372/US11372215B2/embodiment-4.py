"""US11372215B2/embodiment-4: miniature camera lens, 7 elements, 6.262 mm, f/1.87. RayOptics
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
EPD = 6.262 / 1.87
HALF_FIELD = 41.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.702, None),  # 1: stop
    (2.18405, 0.928, (1.4959, 81.66)),
    (7.42901, 0.171, None),
    (9.35382, 0.3, (1.67, 19.39)),
    (6.52729, 0.493, None),  # 5
    (-21.70135, 0.308, (1.67, 19.39)),
    (-18.61498, 0.03, None),
    (-8.20289, 0.485, (1.5444, 55.82)),
    (-7.94887, 0.499, None),
    (13.91745, 0.42, (1.67, 19.39)),  # 10
    (13.24671, 0.493, None),
    (4.97807, 0.6, (1.5444, 55.82)),
    (11.63163, 0.879, None),
    (27.47088, 0.631, (1.5346, 55.7)),
    (2.7324, 0.55, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.204, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.15355, -1.5389e-02, 4.9256e-02, -9.7727e-02, 1.1882e-01, -9.1655e-02, 4.5007e-02, -1.3618e-02, 2.3137e-03, -1.6874e-04),
    3: (0.0, -7.1655e-03, 2.8048e-02, -6.4058e-02, 9.3445e-02, -8.4086e-02, 4.7363e-02, -1.6333e-02, 3.1772e-03, -2.6903e-04),
    4: (0.0, 5.1527e-03, -1.7354e-02, 5.4198e-02, -7.3431e-02, 6.0384e-02, -3.0769e-02, 9.4249e-03, -1.5317e-03, 9.5203e-05),
    5: (0.0, 4.9132e-03, 7.2188e-03, -4.9585e-03, 2.0866e-03, 1.2821e-02, -2.6068e-02, 2.147e-02, -8.3519e-03, 1.2864e-03),
    6: (0.0, -6.2416e-03, -1.7664e-01, 4.4739e-01, -7.1964e-01, 7.4935e-01, -5.0896e-01, 2.1742e-01, -5.2823e-02, 5.5659e-03),
    7: (0.0, 1.7363e-01, -6.1815e-01, 1.0181e+00, -1.054e+00, 7.0411e-01, -3.0467e-01, 8.3383e-02, -1.3212e-02, 9.2923e-04),
    8: (0.0, 2.5552e-01, -7.0932e-01, 1.1101e+00, -1.0923e+00, 6.9267e-01, -2.8258e-01, 7.1897e-02, -1.0415e-02, 6.5715e-04),
    9: (0.0, 2.4448e-02, -5.594e-02, 6.068e-02, -4.261e-02, 2.1155e-02, -7.6479e-03, 1.9039e-03, -2.7948e-04, 1.7572e-05),
    10: (0.0, 1.5655e-02, -4.4068e-02, 3.0212e-02, -1.1611e-02, 9.7794e-04, 9.9039e-04, -4.2568e-04, 7.0632e-05, -4.3692e-06),
    11: (0.0, 1.638e-02, -4.7233e-02, 3.7255e-02, -1.8573e-02, 5.9404e-03, -1.2219e-03, 1.5615e-04, -1.1232e-05, 3.4552e-07),
    12: (0.0, 1.8526e-02, -3.2934e-02, 1.4081e-02, -3.6918e-03, 6.0599e-04, -6.1485e-05, 3.7592e-06, -1.2785e-07, 1.8731e-09),
    13: (0.0, 3.6016e-02, -2.9637e-02, 9.7767e-03, -2.0522e-03, 2.7593e-04, -2.3222e-05, 1.1835e-06, -3.3551e-08, 4.0821e-10),
    14: (0.0, -4.6974e-02, 7.5684e-03, -1.1085e-03, 1.5849e-04, -1.5283e-05, 8.9247e-07, -3.0649e-08, 5.7585e-10, -4.6578e-12),
    15: (-1.0, -6.1068e-02, 1.3898e-02, -2.6242e-03, 3.5017e-04, -3.1329e-05, 1.8266e-06, -6.6756e-08, 1.3964e-09, -1.2821e-11),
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
