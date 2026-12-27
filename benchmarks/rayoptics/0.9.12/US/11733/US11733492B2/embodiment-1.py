"""US11733492B2/embodiment-1: wide-angle lens, 7 elements, 4.884 mm, f/1.88. RayOptics 0.9.12.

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
EPD = 4.884 / 1.88
HALF_FIELD = 45.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.175, None),  # 1: stop
    (-3.626, 0.331, (1.5444, 55.82)),
    (-3.572, 0.03, None),
    (2.282, 0.637, (1.5444, 55.82)),
    (4.772, 0.577, None),  # 5
    (-53.996, 0.714, (1.5444, 55.82)),
    (-5.046, 0.262, None),
    (-5.141, 0.594, (1.67, 19.39)),
    (-19.384, 0.356, None),
    (-4.143, 0.85, (1.5661, 37.71)),  # 10
    (-45.363, 0.031, None),
    (2.501, 0.931, (1.5346, 55.69)),
    (-2.817, 0.306, None),
    (6.687, 0.55, (1.5346, 55.69)),
    (1.238, 0.6, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.521, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.6683, 5.0481e-02, -2.4109e-02, 1.7372e-02, -8.5527e-03, 2.8672e-03, -6.32e-04, 8.7035e-05, -6.7238e-06, 2.195e-07),
    3: (0.92102, 5.2827e-02, -2.5731e-02, 2.5492e-02, -1.6897e-02, 7.4833e-03, -2.1125e-03, 3.5987e-04, -3.2639e-05, 1.1244e-06),
    4: (0.19112, -1.3997e-02, -3.8474e-03, 2.5091e-02, -4.2623e-02, 4.3957e-02, -2.8955e-02, 1.168e-02, -2.6068e-03, 2.4021e-04),
    5: (0.54282, -3.1188e-02, 1.1484e-02, 5.9735e-03, -2.3682e-02, 2.8012e-02, -1.8738e-02, 7.3754e-03, -1.6299e-03, 1.5606e-04),
    6: (-150.0, -1.5475e-02, -1.1305e-02, 3.1429e-02, -6.8212e-02, 9.3841e-02, -8.3045e-02, 4.4359e-02, -1.3062e-02, 1.6238e-03),
    7: (-10.179, -6.2802e-02, 2.0805e-03, 3.2744e-02, -7.3329e-02, 9.2274e-02, -7.1516e-02, 3.269e-02, -8.066e-03, 8.2716e-04),
    8: (-1.5068, -9.807e-02, 1.6704e-02, -1.8548e-02, 2.341e-02, -5.7632e-03, -1.1497e-02, 1.0261e-02, -3.2265e-03, 3.5467e-04),
    9: (-150.0, -3.0307e-02, -1.9153e-03, 6.5733e-03, -9.9009e-03, 9.4036e-03, -5.3031e-03, 1.7254e-03, -2.9559e-04, 2.0624e-05),
    10: (-0.18392, 5.1444e-02, -1.4446e-02, -1.3296e-03, 1.8517e-03, -1.9978e-04, -2.7022e-04, 1.299e-04, -2.3011e-05, 1.4659e-06),
    11: (150.0, -1.0845e-01, 6.0485e-02, -2.8632e-02, 1.1775e-02, -3.648e-03, 7.5876e-04, -9.6492e-05, 6.6766e-06, -1.9082e-07),
    12: (-11.635, 1.2318e-02, 2.5856e-05, -7.9703e-03, 4.6641e-03, -1.4e-03, 2.4393e-04, -2.4885e-05, 1.3858e-06, -3.2598e-08),
    13: (-1.3877, 1.8307e-01, -9.2514e-02, 2.6801e-02, -5.0108e-03, 5.9364e-04, -4.1966e-05, 1.5436e-06, -1.732e-08, -2.8709e-10),
    14: (-0.32882, -4.8307e-02, -7.8065e-03, 5.2355e-03, -9.8572e-04, 1.0128e-04, -6.3455e-06, 2.4324e-07, -5.2722e-09, 4.9716e-11),
    15: (-4.3916, -3.8071e-02, 7.9332e-03, -1.1184e-03, 1.2076e-04, -9.8867e-06, 5.5495e-07, -1.9327e-08, 3.7088e-10, -2.9898e-12),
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
