"""US10416414B2/embodiment-1: miniature camera lens, 7 elements, 3.899 mm, f/2.15. RayOptics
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
EPD = 3.899 / 2.15
HALF_FIELD = 37.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.05, None),  # 1: stop
    (47.277, 0.22, (1.6613, 20.37)),
    (16.745, 0.03, None),
    (2.085, 0.62, (1.5352, 56.09)),
    (-15.292, 0.571, None),  # 5
    (-5.81, 0.318, (1.6397, 23.53)),
    (-25.822, 0.159, None),
    (-3.377, 0.264, (1.6613, 20.37)),
    (-3.223, 0.23, None),
    (-2.381, 0.735, (1.5352, 56.09)),  # 10
    (-0.863, 0.035, None),
    (14.567, 0.421, (1.882, 37.22)),
    (3.984, 0.05, None),
    (2.015, 0.35, (1.8211, 24.06)),
    (0.996, 0.763, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.8969e-02, 4.3411e-02, -3.4e-02, -6.2598e-02, 8.1516e-02, 3.2997e-02, -5.0043e-02),
    3: (0.0, 3.9322e-02, -6.108e-02, 4.7915e-02, -2.6554e-03, 6.8715e-04, 0.0, 0.0),
    4: (-0.21059, 5.0591e-02, -1.2583e-01, 8.1273e-02, 3.8626e-02, -9.2157e-02, 1.5637e-02, 1.9927e-02),
    5: (0.0, -6.3695e-02, 4.7744e-02, -1.8088e-01, 1.6243e-01, 4.3681e-02, -1.6893e-01, 8.1692e-02),
    6: (0.0, -1.1481e-01, 2.4436e-02, -6.896e-02, 3.0915e-02, 2.746e-02, 4.2764e-02, -3.3094e-02),
    7: (0.0, -4.5329e-02, 2.1889e-02, -3.1051e-02, 3.5436e-03, 5.8704e-03, 3.9796e-03, 2.1728e-03),
    8: (6.1676, -3.5706e-02, 3.5807e-02, 3.7724e-02, -1.524e-02, -2.9955e-03, 5.1e-03, 1.1755e-04),
    9: (0.72078, -7.752e-02, 5.1736e-02, -7.318e-03, 1.7234e-02, 4.2166e-03, -5.36e-03, 4.7885e-06),
    10: (0.11942, -2.5202e-03, 2.3624e-02, -5.7878e-03, -3.2797e-03, 4.6635e-04, -2.2156e-06, 0.0),
    11: (-3.082, -5.7643e-02, 3.1365e-02, -3.6773e-03, -2.5993e-04, -2.5974e-04, 2.8652e-06, 0.0),
    12: (0.0, -2.2236e-02, 3.9295e-03, -7.8877e-05, -1.1479e-04, 2.6785e-05, -1.3012e-06, -9.7258e-08),
    13: (-10.0, -1.6247e-02, -1.7884e-03, 3.8286e-04, -1.2118e-04, 1.3062e-05, -1.4054e-07, 1.0122e-07),
    14: (-3.7952, -4.5408e-02, 4.2962e-03, -4.3151e-04, -1.6635e-05, 1.3665e-06, 2.5834e-07, 1.3919e-07),
    15: (-5.4486, -3.1595e-02, 3.204e-03, -3.0236e-05, -8.8484e-06, -3.6895e-07, -1.5621e-07, 2.5085e-08),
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
