"""US11194124B2/embodiment-2: miniature camera lens, 7 elements, 5.517 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.517 / 1.9
HALF_FIELD = 35.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.47, 0.45, (1.5439, 55.95)),
    (3.915, 0.295, None),
    (4.194, 0.696, (1.5439, 55.95)),
    (-6.532, 0.055, None),  # 5
    (-30.764, 0.23, (1.651, 21.51)),
    (5.798, 0.329, None),
    (-219.01, 0.856, (1.9515, 29.83)),
    (-219.429, 0.314, None),
    (25.814, 0.59, (1.615, 25.92)),  # 10
    (-4.657, 0.525, None),
    (19.663, 0.646, (1.9515, 29.83)),
    (2.986, 0.293, None),
    (5.42, 0.612, (1.651, 21.51)),
    (3.613, 0.082, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.649, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.6395e-02, -6.7659e-03, -1.3205e-03, -7.4565e-04, 8.9784e-05, 4.6899e-05, 2.0575e-06),
    3: (0.0, -3.0618e-02, -6.6434e-03, -3.7941e-04, 2.6204e-04, 5.7898e-04, -2.0957e-04, 7.1684e-06),
    4: (0.0, -2.1557e-02, -1.604e-03, 3.3406e-03, 1.8981e-03, -4.8548e-04, -6.6078e-05, 8.2442e-06),
    5: (0.0, -1.0521e-02, -2.8161e-03, 1.3067e-03, 6.8866e-04, 1.031e-04, 4.9814e-05, -4.6086e-05),
    6: (0.0, -2.5654e-03, 4.8236e-03, -2.655e-02, 1.1952e-02, 3.9134e-03, -3.1435e-03, 4.8661e-04),
    7: (0.0, 2.2613e-04, -4.6077e-03, 4.6787e-05, -1.6987e-02, 1.727e-02, -5.4008e-03, 5.5759e-04),
    8: (0.0, -2.503e-02, -1.8346e-03, 2.2481e-02, -2.9713e-02, 1.5909e-02, -3.4212e-03, 2.1627e-04),
    9: (0.0, -3.2184e-02, -1.6681e-02, 2.6539e-02, -1.939e-02, 7.8313e-03, -1.5809e-03, 1.2402e-04),
    10: (0.0, 2.7167e-02, -6.7001e-02, 4.6998e-02, -2.4109e-02, 7.0171e-03, -8.9082e-04, 1.7199e-05),
    11: (0.0, 7.612e-02, -6.703e-02, 3.962e-02, -1.7449e-02, 4.8486e-03, -7.1662e-04, 4.2571e-05),
    12: (-1134.8, -1.3185e-02, -4.5446e-02, 3.179e-02, -1.3423e-02, 3.3288e-03, -4.4108e-04, 2.439e-05),
    13: (0.0, -7.6204e-02, 1.4372e-02, -4.0103e-04, -7.8886e-04, 1.902e-04, -1.8152e-05, 6.2932e-07),
    14: (0.0, -1.0448e-01, 4.0567e-02, -6.689e-03, -1.2962e-04, 1.8316e-04, -2.2145e-05, 8.6485e-07),
    15: (0.0, -9.2156e-02, 2.8954e-02, -6.4523e-03, 9.1382e-04, -7.8808e-05, 3.7283e-06, -7.4346e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
