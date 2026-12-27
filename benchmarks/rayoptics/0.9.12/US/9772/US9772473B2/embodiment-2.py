"""US9772473B2/embodiment-2: miniature camera lens, 5 elements, 3.398 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.398 / 2.2
HALF_FIELD = 40.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.32399, 0.526, (1.5441, 56.12)),
    (355.53042, 0.048, None),
    (-6.55181, 0.209, (1.6397, 23.53)),
    (7.80198, 0.312, None),  # 5
    (14.8934, 0.215, (1.6397, 23.53)),
    (9.69845, 0.381, None),
    (-4.68363, 0.551, (1.5441, 56.12)),
    (-1.05516, 0.416, None),
    (-2.36387, 0.3, (1.5352, 56.12)),  # 10
    (1.77356, 0.38, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.376, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.7911e-02, 2.5431e-02, -1.2792e-01, -1.7725e-03, 6.3301e-02, 5.067e-02, -3.7296e-01),
    3: (0.0, -4.4912e-02, -5.6503e-02, 6.3064e-02, -1.9455e-01, -1.7115e-01, 3.6001e-02, 2.0336e-01),
    4: (0.0, 7.9233e-02, 8.9081e-02, -4.5298e-02, -9.0888e-02, -9.4864e-02, 1.4091e-02, 3.3084e-01),
    5: (70.744, 1.0782e-01, 3.1113e-02, 5.8667e-02, 1.1929e-01, -2.3499e-01, -2.5205e-01, 4.3843e-01),
    6: (117.71, -2.8027e-01, 2.5389e-02, -8.7283e-02, 3.4021e-04, 3.0528e-01, 3.8505e-01, -5.4463e-01),
    7: (93.813, -1.9537e-01, -5.4123e-02, 2.4909e-02, 5.9591e-02, 5.4918e-02, 4.7985e-02, -2.8041e-02),
    8: (12.084, 1.434e-02, -1.2626e-02, -3.8186e-02, 4.0802e-03, 2.9598e-03, 1.6856e-03, 2.7792e-03),
    9: (-3.6624, -6.4987e-02, 9.4751e-02, -4.2001e-02, 6.8207e-03, -8.7852e-04, 5.3131e-04, -2.0015e-04),
    10: (-3.9477, -4.3255e-02, 1.4072e-02, 7.3052e-04, -3.2464e-04, -2.0455e-05, -6.4815e-06, 2.1743e-06),
    11: (-15.889, -6.1925e-02, 1.8415e-02, -4.778e-03, 5.8024e-04, -4.1232e-05, -7.1163e-07, 6.3085e-07),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
