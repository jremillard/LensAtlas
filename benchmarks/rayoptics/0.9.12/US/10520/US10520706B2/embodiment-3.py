"""US10520706B2/embodiment-3: miniature camera lens, 6 elements, 3.775 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.775 / 2.1
HALF_FIELD = 38.205

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.3687, 0.23, (1.6713, 19.24)),
    (1.7523, 0.03, None),
    (1.6436, 0.577, (1.5445, 55.99)),
    (-14.3534, 0.595, None),  # 5
    (-57.3986, 0.268, (1.6713, 19.24)),
    (9.9305, 0.277, None),
    (-2.4361, 0.634, (1.5449, 55.93)),
    (-1.8221, 0.03, None),
    (6.7188, 0.471, (1.8515, 40.78)),  # 10
    (-11.1094, 0.672, None),
    (-1.8669, 0.23, (1.5352, 56.09)),
    (4.4328, 0.147, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.2209, -6.0564e-02, -8.0355e-03, -6.3713e-03, -9.5968e-02, 2.4203e-01, -2.4173e-01, 9.0441e-02),
    3: (-6.8027, -1.6513e-02, 3.4889e-02, -2.4552e-01, 3.8468e-01, -3.4784e-01, 1.6781e-01, -2.8525e-02),
    4: (-6.6588, 1.0055e-01, 2.739e-02, -1.1937e-01, 1.6125e-01, -7.6793e-02, -9.8251e-03, 1.5587e-02),
    5: (-65.511, -2.8449e-02, 3.1646e-03, 9.8966e-02, -1.989e-01, 3.0153e-01, -2.5858e-01, 8.5266e-02),
    6: (98.44, -1.9815e-01, -6.1341e-03, 7.6755e-02, -4.4021e-02, -1.5555e-02, 5.5471e-02, -3.5352e-02),
    7: (-8.0045, -1.3673e-01, 1.0914e-02, 1.7541e-02, 4.9382e-03, 2.5798e-03, -4.9395e-03, 1.2057e-03),
    8: (2.8932, 1.1514e-01, -6.712e-02, 1.316e-02, 6.9037e-03, -2.8023e-03, -3.2591e-03, 3.0703e-03),
    9: (-4.3397, -7.4304e-02, 2.5494e-02, -5.155e-03, -2.5693e-03, -8.683e-04, 6.9639e-05, 3.1673e-04),
    10: (3.8141, -4.6988e-02, 5.3486e-03, -3.8777e-03, -7.9497e-04, 1.9857e-04, 9.2926e-05, -1.1785e-05),
    11: (22.554, 2.498e-03, -1.0797e-02, 1.826e-04, 2.1347e-04, 3.0025e-05, 4.7673e-06, 1.4898e-07),
    12: (-4.9743, -6.375e-02, 7.8884e-03, 1.4585e-03, -5.1302e-05, -2.7858e-05, -3.6792e-06, 1.0363e-06),
    13: (-1.7924, -5.9927e-02, 1.3221e-02, -1.5702e-03, 1.4339e-05, 6.9497e-06, 5.0547e-07, -1.0736e-07),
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
