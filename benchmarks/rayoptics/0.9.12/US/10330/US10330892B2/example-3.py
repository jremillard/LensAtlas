"""US10330892B2/example-3: miniature camera lens, 8 elements, 8.04 mm, f/1.6. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 8.04 / 1.6
HALF_FIELD = 32.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.103, 1.23, (1.5443, 55.86)),  # 1
    (-27.753, 0.0, None),
    (0.0, 0.03, None),  # 3: stop
    (3.369, 0.309, (1.6503, 21.54)),
    (2.381, 0.929, None),  # 5
    (-11.32, 0.646, (1.5348, 55.66)),
    (-5.835, 0.05, None),
    (81.765, 0.51, (1.6503, 21.54)),
    (30.782, 0.05, None),
    (4.661, 0.449, (1.5348, 55.66)),  # 10
    (4.79, 1.077, None),
    (-5.899, 0.652, (1.5443, 55.86)),
    (-2.951, 0.1, None),
    (-10.761, 1.333, (1.6142, 25.58)),
    (-13.519, 0.429, None),  # 15
    (121.143, 0.6, (1.5348, 55.66)),
    (3.27, 0.34, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.964, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 1.327e-03, -1.199e-03, 2.627e-04, -2.953e-05, 0.0, 0.0, 0.0),
    2: (0.0, 2.083e-03, 7.487e-04, -2.155e-04, 7.596e-06, 0.0, 0.0, 0.0),
    4: (0.0, -3.974e-02, 1.139e-02, -2.023e-03, 1.416e-04, 0.0, 0.0, 0.0),
    5: (0.0, -5.096e-02, 1.304e-02, -3.178e-03, 4.242e-04, -3.415e-05, 0.0, 0.0),
    6: (0.0, 1.086e-02, -2.093e-03, 7.399e-04, -1.091e-04, 0.0, 0.0, 0.0),
    7: (0.0, 2.907e-03, 7.891e-04, -2.408e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.442e-02, 2.008e-03, -7.997e-04, 9.894e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.144e-02, -7.33e-04, 1.653e-04, 0.0, 0.0, 0.0, 0.0),
    10: (0.5757, -1.515e-02, -8.9e-04, 1.139e-04, 0.0, 0.0, 0.0, 0.0),
    11: (0.4969, -1.257e-02, -3.9e-04, -5.921e-05, 0.0, 0.0, 0.0, 0.0),
    12: (0.336, -3.038e-03, 6.876e-04, -2.187e-04, 0.0, 0.0, 0.0, 0.0),
    13: (-1.856, -2.535e-03, 1.438e-03, -5.375e-04, 5.146e-05, 0.0, 0.0, 0.0),
    14: (0.0, -5.949e-04, 1.497e-03, -1.256e-03, 2.933e-04, -3.619e-05, 1.731e-06, 0.0),
    15: (0.0, 8.085e-03, -4.226e-03, 8.919e-04, -1.147e-04, 8.832e-06, -3.784e-07, 6.966e-09),
    16: (0.0, -2.818e-02, 1.107e-03, 3.887e-04, -5.223e-05, 2.664e-06, -5.801e-08, 3.891e-10),
    17: (-7.683, -2.148e-02, 2.688e-03, -2.418e-04, 1.434e-05, -4.769e-07, 6.549e-09, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
