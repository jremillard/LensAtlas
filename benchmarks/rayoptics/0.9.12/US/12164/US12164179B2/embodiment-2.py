"""US12164179B2/embodiment-2: miniature camera lens, 7 elements, 7.127 mm, f/2.05. RayOptics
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
EPD = 7.127 / 2.05
HALF_FIELD = 41.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.706, None),  # 1: stop
    (2.317, 1.023, (1.4959, 81.65)),
    (11.745, 0.113, None),
    (9.867, 0.31, (1.5835, 30.27)),
    (5.022, 0.515, None),  # 5
    (-13.775, 0.403, (1.5438, 56.03)),
    (-16.635, 0.03, None),
    (11.761, 0.381, (1.67, 19.39)),
    (13.186, 0.805, None),
    (-75.57, 0.485, (1.5661, 37.71)),  # 10
    (139.202, 0.324, None),
    (3.723, 0.959, (1.5438, 56.03)),
    (4.804, 0.971, None),
    (-5.606, 0.667, (1.5438, 56.03)),
    (53.39, 0.335, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.22132, 2.3218e-03, -1.465e-02, 2.5352e-02, -2.6221e-02, 1.6645e-02, -6.653e-03, 1.622e-03, -2.2e-04, 1.2474e-05),
    3: (0.0, -4.5835e-03, -1.2544e-02, 2.7443e-02, -2.8252e-02, 1.7832e-02, -7.1667e-03, 1.7854e-03, -2.5066e-04, 1.4878e-05),
    4: (0.0, -1.5984e-02, 7.7575e-03, 6.6297e-03, -1.1456e-02, 1.0566e-02, -6.1034e-03, 2.1946e-03, -4.3666e-04, 3.6252e-05),
    5: (0.0, 7.4048e-03, -4.7875e-02, 1.4635e-01, -2.3085e-01, 2.2953e-01, -1.4459e-01, 5.6141e-02, -1.224e-02, 1.1542e-03),
    6: (0.0, -2.5799e-03, -2.0565e-02, 5.2558e-02, -8.5991e-02, 8.3756e-02, -5.1411e-02, 1.9671e-02, -4.2655e-03, 4.0093e-04),
    7: (0.0, -1.1225e-01, 2.818e-01, -4.8618e-01, 5.7612e-01, -4.662e-01, 2.4834e-01, -8.2915e-02, 1.5765e-02, -1.3087e-03),
    8: (0.0, -1.203e-01, 2.2412e-01, -3.8246e-01, 4.6435e-01, -3.8404e-01, 2.0762e-01, -7.0009e-02, 1.3392e-02, -1.1133e-03),
    9: (0.0, -3.5511e-02, 7.0871e-03, -2.7283e-03, 1.6996e-03, -1.0522e-03, 2.8103e-04, 1.7286e-05, -1.7979e-05, 1.9765e-06),
    10: (0.0, 1.8586e-02, -3.0995e-02, 2.3183e-02, -1.1974e-02, 3.8599e-03, -7.6648e-04, 8.7274e-05, -4.7425e-06, 7.0217e-08),
    11: (0.0, 2.4267e-03, -2.5105e-02, 1.9271e-02, -8.1611e-03, 2.0843e-03, -3.2722e-04, 3.0987e-05, -1.6282e-06, 3.653e-08),
    12: (-0.6319, -2.3867e-02, -1.492e-02, 8.0515e-03, -2.078e-03, 3.155e-04, -2.891e-05, 1.5727e-06, -4.6919e-08, 5.9362e-10),
    13: (0.0, 3.0158e-03, -1.8118e-02, 6.7053e-03, -1.4814e-03, 2.106e-04, -1.927e-05, 1.0932e-06, -3.481e-08, 4.7323e-10),
    14: (0.0, 1.9176e-02, -2.0847e-02, 5.5309e-03, -7.3726e-04, 5.9041e-05, -2.9836e-06, 9.3775e-08, -1.6827e-09, 1.322e-11),
    15: (0.0, 1.8676e-02, -1.743e-02, 4.0682e-03, -5.0154e-04, 3.7845e-05, -1.8159e-06, 5.4308e-08, -9.2548e-10, 6.87e-12),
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
