"""US11269162B2/embodiment-2: miniature camera lens, 7 elements, 5.18 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.18 / 1.9
HALF_FIELD = 37.335

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.624, 0.432, (1.5439, 55.95)),
    (4.603, 0.271, None),
    (6.248, 0.588, (1.5439, 55.95)),
    (-6.614, 0.055, None),  # 5
    (62.61, 0.23, (1.6613, 20.37)),
    (5.248, 0.637, None),
    (-31.425, 0.533, (1.9515, 29.83)),
    (-31.621, 0.492, None),
    (3.793, 0.755, (1.5672, 37.49)),  # 10
    (5.74, 0.496, None),
    (2.052, 0.486, (1.5672, 37.49)),
    (3.06, 0.348, None),
    (-6.472, 0.39, (1.9515, 29.83)),
    (6.469, 0.066, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.4709e-02, -9.0871e-03, -1.814e-04, -9.7025e-04, -1.9767e-04, 1.8397e-04, 1.6772e-06),
    3: (0.0, -2.6817e-02, -8.7546e-03, -1.7358e-04, 4.7826e-04, 6.775e-04, -2.4715e-04, 7.8087e-06),
    4: (0.0, -1.7841e-02, -1.121e-03, 3.2642e-03, 1.7189e-03, -4.1567e-04, -2.5261e-05, 1.2533e-07),
    5: (0.0, -1.0046e-02, -3.2098e-03, 9.2712e-04, 4.7859e-04, 1.639e-04, 6.5937e-05, -1.9327e-05),
    6: (0.0, -1.5119e-02, -6.6148e-03, 2.4856e-03, -7.5675e-03, 8.5688e-03, -2.9823e-03, 3.4201e-04),
    7: (0.0, -1.1249e-02, -2.9646e-03, 4.0918e-03, -8.2722e-03, 7.7908e-03, -2.6569e-03, 3.3009e-04),
    8: (0.0, -4.1354e-02, 3.7165e-02, -4.9071e-02, 3.9534e-02, -1.9541e-02, 5.294e-03, -5.8775e-04),
    9: (0.0, -6.1225e-02, 4.1672e-02, -3.8602e-02, 2.2955e-02, -8.3376e-03, 1.6764e-03, -1.4025e-04),
    10: (0.0, -7.709e-02, 6.5515e-02, -4.7118e-02, 1.9379e-02, -4.941e-03, 7.1383e-04, -4.4801e-05),
    11: (0.0, -1.1637e-01, 1.024e-01, -5.6448e-02, 1.7932e-02, -3.4443e-03, 3.6589e-04, -1.6155e-05),
    12: (-1.2412, -1.2952e-01, 1.6666e-02, -6.1239e-03, 2.895e-03, -7.815e-04, 1.087e-04, -5.8659e-06),
    13: (0.0, -1.944e-02, -2.7249e-02, 1.3923e-02, -3.5208e-03, 4.7573e-04, -3.3389e-05, 9.6182e-07),
    14: (0.0, 9.3892e-03, 8.2327e-03, -4.4707e-03, 9.4937e-04, -1.1897e-04, 8.0633e-06, -2.1374e-07),
    15: (0.0, -3.798e-02, 1.0559e-02, -1.9121e-03, 1.8438e-04, -9.0995e-06, 1.7559e-07, 5.1734e-10),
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
