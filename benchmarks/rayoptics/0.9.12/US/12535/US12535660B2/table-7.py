"""US12535660B2/table-7: wide-angle lens, 7 elements, 3.862 mm, f/1.9696. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.862 / 1.9696
HALF_FIELD = 56.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.9318, 0.5097, (1.5458, 56)),  # 1
    (21.453, 0.0945, None),
    (1.4788, 0.3915, (1.5458, 56)),
    (2.2263, 0.4156, None),
    (0.0, 0.0279, None),  # 5: stop
    (8.8944, 1.1131, (1.5458, 56)),
    (-2.9169, 0.42, None),
    (-4.0175, 0.2817, (1.6769, 19.2)),
    (47.5355, 0.0937, None),
    (-17.276, 0.9636, (1.5458, 56)),  # 10
    (-1.2934, 0.03, None),
    (3.1154, 0.39, (1.5699, 37.4)),
    (1.5843, 0.6732, None),
    (3.0857, 0.46, (1.5458, 56)),
    (1.4181, 0.3642, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-59.9009, 7.22e-02, -4.65e-02, 2.84e-02, -1.41e-02, 5.2e-03, -1.4e-03, 3e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (43.9925, 1.433e-01, -2.558e-01, 3.616e-01, -4.175e-01, 3.698e-01, -2.441e-01, 1.191e-01, -4.28e-02, 1.13e-02, -2.1e-03, 3e-04, 0.0, 0.0, 0.0),
    3: (-3.8006, 1.459e-01, -2.686e-01, 4.64e-01, -7.542e-01, 8.294e-01, -5.971e-01, 2.922e-01, -9.98e-02, 2.4e-02, -4e-03, 5e-04, 0.0, 0.0, 0.0),
    4: (2.7003, 0.0, -4.7e-03, 6.4e-03, -2.23e-01, 2.064e-01, 8.577e-01, -2.7173e+00, 3.7676e+00, -3.0895e+00, 1.6084e+00, -5.378e-01, 1.12e-01, -1.33e-02, 7e-04),
    6: (44.5804, -6.2e-03, -2.9e-03, -1.37e-02, 1.5e-02, -1.2e-02, 7.1e-03, -2.8e-03, 7e-04, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.9778, -4.93e-02, -8.74e-02, 7.996e-01, -4.0213e+00, 1.25494e+01, -2.59233e+01, 3.63952e+01, -3.46942e+01, 2.1614e+01, -7.7179e+00, 6.704e-01, 6.379e-01, -2.626e-01, 3.3e-02),
    8: (4.0515, -2.894e-01, 8.848e-01, -3.7181e+00, 1.14592e+01, -2.56384e+01, 4.31046e+01, -5.48988e+01, 5.26184e+01, -3.74218e+01, 1.93228e+01, -7.0004e+00, 1.6796e+00, -2.389e-01, 1.52e-02),
    9: (-98.0709, -4.837e-01, 1.7306e+00, -4.6741e+00, 8.1815e+00, -9.6118e+00, 7.912e+00, -4.6828e+00, 2.0151e+00, -6.299e-01, 1.412e-01, -2.21e-02, 2.3e-03, -1e-04, 0.0),
    10: (91.1133, -3.583e-01, 1.5691e+00, -3.8989e+00, 6.0012e+00, -6.161e+00, 4.4163e+00, -2.2691e+00, 8.456e-01, -2.285e-01, 4.42e-02, -6e-03, 5e-04, 0.0, 0.0),
    11: (-1.0202, 9.78e-02, 1.24e-02, -1.591e-01, 2.603e-01, -2.836e-01, 2.292e-01, -1.348e-01, 5.63e-02, -1.65e-02, 3.3e-03, -5e-04, 0.0, 0.0, 0.0),
    12: (-42.6696, 9.82e-02, -1.059e-01, 5.19e-02, -1.67e-02, 3.6e-03, -5e-04, 1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-11.2025, 4.25e-02, -3.22e-02, 1.02e-02, -1.9e-03, 2e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-99.0, -6.9e-02, 2.77e-02, -7e-03, 1.2e-03, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-10.8419, -2.01e-02, 1.5e-03, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
