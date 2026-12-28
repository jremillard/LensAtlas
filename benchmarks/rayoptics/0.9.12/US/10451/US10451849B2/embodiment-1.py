"""US10451849B2/embodiment-1: miniature camera lens, 7 elements, 3.91 mm, f/2.15. RayOptics 0.9.12.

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
EPD = 3.91 / 2.15
HALF_FIELD = 37.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.8782, 0.18, (1.6713, 19.24)),
    (2.0529, 0.128, None),
    (2.302, 0.486, (1.5445, 55.99)),
    (92.7553, 0.08, None),  # 5
    (3.1141, 0.304, (1.6713, 19.24)),
    (3.0935, 0.433, None),
    (7.4165, 0.43, (1.6713, 19.24)),
    (4.521, 0.351, None),
    (-7.8081, 1.049, (1.5352, 56.12)),  # 10
    (-1.0201, 0.02, None),
    (9.1109, 0.227, (1.5352, 56.12)),
    (4.8886, 0.1, None),
    (4.6257, 0.64, (1.729, 54.04)),
    (1.2367, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.141, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.58065, -3.139e-02, -3.9353e-03, 6.3925e-03, 2.4985e-03, -8.2761e-03, 5.089e-03, 0.0),
    3: (-1.9155, -1.6241e-02, -4.7202e-03, 2.9494e-03, -3.1796e-04, -8.1258e-03, 3.6433e-03, 0.0),
    4: (-2.7572, -1.1928e-02, -3.2577e-02, -2.8128e-02, -9.0321e-03, 3.0583e-03, -1.5416e-02, 0.0),
    5: (0.0, -6.8491e-02, -2.9891e-02, -1.4301e-02, -5.1874e-03, 2.4872e-03, 1.9787e-03, -2.3217e-03),
    6: (0.0, -5.3283e-04, 6.5571e-03, 3.4846e-03, 3.0371e-04, 5.9385e-03, 2.9116e-03, -1.5925e-03),
    7: (0.0, -1.8727e-03, 9.2362e-03, 5.0383e-03, -3.3228e-03, -6.0808e-03, 1.786e-03, 4.3974e-03),
    8: (-4.2084, -1.098e-01, -1.5205e-02, -8.7272e-03, 9.6686e-03, -2.7435e-03, 5.1447e-03, -5.5125e-03),
    9: (8.6813, -7.3668e-02, -6.6205e-03, 2.1845e-03, 2.3006e-04, -3.955e-04, 0.0, 0.0),
    10: (-11.845, 5.1046e-03, 1.8088e-02, -7.4614e-03, -7.7273e-05, 4.2536e-04, 0.0, 0.0),
    11: (-3.0829, -5.9722e-02, 2.0395e-02, -1.8119e-03, 5.8187e-04, 0.0, 0.0, 0.0),
    12: (6.1107, -2.7938e-02, 1.8261e-03, 1.7122e-04, -1.0516e-05, 0.0, 0.0, 0.0),
    13: (-0.48458, -1.7977e-03, -2.9388e-04, -3.1162e-05, 1.5995e-06, 0.0, 0.0, 0.0),
    14: (-3.81, -1.9877e-03, -4.7599e-06, 4.0631e-06, 2.491e-06, 0.0, 0.0, 0.0),
    15: (-5.8663, -1.2068e-02, 1.8564e-03, -1.8986e-04, 9.1068e-06, 0.0, 0.0, 0.0),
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
