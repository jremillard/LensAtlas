"""US10649180B2/embodiment-1: miniature camera lens, 6 elements, 3.725 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.725 / 2.2
HALF_FIELD = 38.475

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.075, None),  # 1: stop
    (2.688, 0.24, (1.5352, 56.09)),
    (1.798, 0.04, None),
    (1.199, 0.2, (1.5533, 71.68)),
    (1.834, 0.21, None),  # 5
    (2.599, 0.295, (1.6713, 19.24)),
    (1.665, 0.089, None),
    (4.981, 0.748, (1.5352, 56.09)),
    (-2.327, 0.788, None),
    (-2.431, 0.448, (1.5352, 56.09)),  # 10
    (-1.333, 0.396, None),
    (3.541, 0.538, (1.5352, 56.09)),
    (1.069, 0.498, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.70132, -2.9766e-02, 1.1955e-01, -1.1838e-01, 1.3197e-01, 2.5566e-02, -1.2466e-01, 1.1649e-01),
    3: (-13.439, -2.0885e-01, 1.6101e-01, 2.6649e-01, -2.9832e-01, -8.9303e-02, 1.2675e-02, 3.6833e-01),
    4: (0.16194, -3.5163e-01, 3.7194e-02, -1.1669e-01, -1.3181e-01, -2.6832e-02, 2.1394e-01, 0.0),
    5: (0.99745, 1.2417e-01, -3.401e-01, 1.1256e-02, 7.3411e-02, 1.2791e-03, -1.7857e-02, -3.8547e-02),
    6: (-0.98578, -2.4686e-01, 1.5112e-01, -1.1448e-02, -1.1994e-02, -3.6388e-02, -3.3911e-02, 0.0),
    7: (0.034687, -2.5496e-01, 1.3583e-01, -5.0798e-02, -1.6269e-02, -1.5288e-03, 9.5531e-03, -2.8663e-03),
    8: (-4.2671, 4.5887e-02, -1.1704e-02, -1.6905e-02, 4.0874e-03, 4.268e-03, -7.5853e-04, -3.5519e-04),
    9: (-0.82406, -1.094e-02, 4.3296e-03, -8.8533e-03, 2.0132e-03, 2.5935e-03, 5.5513e-04, -2.6461e-04),
    10: (0.0, 4.4455e-02, -3.0947e-03, 3.6237e-03, -2.6768e-03, 5.7161e-04, 1.5682e-05, 0.0),
    11: (-1.0776, 7.936e-02, -1.1006e-02, 3.6992e-03, 6.7937e-04, -4.6638e-05, -7.419e-05, 0.0),
    12: (-54.114, -8.6262e-02, 1.5384e-02, -1.3801e-03, -3.6317e-04, 3.4574e-05, 2.7315e-05, -5.1011e-06),
    13: (-4.5909, -5.4012e-02, 1.5039e-02, -2.8586e-03, 2.1531e-04, 1.4367e-05, -4.5443e-06, 2.8261e-07),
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
