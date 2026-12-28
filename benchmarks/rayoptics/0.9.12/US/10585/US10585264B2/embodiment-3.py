"""US10585264B2/embodiment-3: miniature camera lens, 6 elements, 3.717 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.717 / 1.8
HALF_FIELD = 43.375

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.021, None),  # 1: stop
    (4.93, 0.438, (1.7049, 67.25)),
    (6.186, 0.054, None),
    (5.125, 0.827, (1.6523, 48.6)),
    (-7.921, 0.051, None),  # 5
    (-5.54, 0.237, (1.6052, 25.3)),
    (-2.428, 0.164, None),
    (-1.621, 0.244, (1.615, 25.3)),
    (-7.624, 0.177, None),
    (5.029, 0.535, (1.544, 56.2)),  # 10
    (-1.91, 1.013, None),
    (-3.045, 0.353, (1.7167, 40.88)),
    (3.501409, 0.448, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.3152018, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.6296, -2.7620135e-02, -1.1957216e-02, -1.987303e-03, -2.0651503e-02, 2.9052934e-02, -1.7417944e-02, 2.786999e-03),
    3: (25.935, -1.9458243e-01, 6.6257207e-02, -3.092062e-02, 7.795164e-03, -4.207086e-03, -3.667191e-03, -5.12928e-04),
    4: (17.203, -1.9089987e-01, 2.9222617e-02, 1.175206e-02, -2.3555804e-02, 1.0108492e-02, -1.116746e-02, 9.24191e-04),
    5: (-90.732, -9.2754989e-02, -1.668011e-01, 1.6924432e-01, -5.1251925e-02, 2.971418e-03, -9.6521e-04, 4.29693e-04),
    6: (7.5289, -5.618034e-02, -1.7146437e-01, 1.3564289e-01, 2.941458e-03, -9.630202e-03, -3.190242e-03, 1.15467e-03),
    7: (-2.5501, -2.3275951e-02, -8.0577852e-02, 8.7654214e-02, -1.6766202e-02, 2.706728e-03, -2.107818e-03, 3.79195e-04),
    8: (-0.24586, -1.4549747e-02, 6.2318298e-02, 2.9518368e-02, -1.3081049e-02, -5.301662e-03, 2.290247e-03, -1.05239e-04),
    9: (-8.1704, -8.5518031e-02, 7.6856874e-02, -1.7685797e-02, -1.344717e-03, 7.48762e-04, -2.17988e-04, 1.11e-05),
    10: (7.5771, -4.6583585e-02, 2.457282e-02, -2.3008503e-02, 6.374929e-03, -1.063895e-03, -1.92e-05, 5.67e-05),
    11: (-0.37831, 1.1592456e-01, -3.4993261e-02, 3.478448e-03, 3.96321e-04, -1.38113e-04, 1.08078e-04, 2.43e-05),
    12: (0.17716, 2.8619916e-02, -5.2462016e-02, 2.4841129e-02, -7.271248e-03, 9.16006e-04, 1.46904e-04, -3.81e-05),
    13: (-0.6875, -4.8159771e-02, 6.637598e-03, -4.21513e-04, -4.31e-05, 1.14e-05, -8.1e-07, 1.25e-08),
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
