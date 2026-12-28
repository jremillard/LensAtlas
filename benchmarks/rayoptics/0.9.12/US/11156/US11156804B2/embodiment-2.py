"""US11156804B2/embodiment-2: miniature camera lens, 6 elements, 3.626 mm, f/2.05. RayOptics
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
EPD = 3.626 / 2.05
HALF_FIELD = 38.62

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.623, 0.22, (1.671, 19.243)),
    (1.167, 0.064, None),
    (1.82, 0.249, (1.545, 55.987)),
    (3.632, 0.03, None),  # 5
    (2.196, 0.489, (1.595, 67.736)),
    (-50.272, 0.707, None),
    (-6.855, 0.372, (1.545, 55.987)),
    (-2.898, 0.321, None),
    (-0.809, 0.234, (1.636, 23.972)),  # 10
    (-1.071, 0.03, None),
    (2.319, 0.919, (1.755, 52.321)),
    (1.587, 0.757, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-3.9124, -1.4302e-01, 1.7808e-01, -2.3805e-01, 1.6258e-01, 8.9484e-02, -1.6055e-01, 5.706e-02),
    3: (-3.1854, -1.9108e-01, 2.2261e-01, -1.2914e-01, -2.459e-01, 2.2844e-01, 4.5521e-01, -3.7901e-01),
    4: (1.6476, -1.5416e-01, 2.5359e-01, -1.8301e-01, -4.3226e-01, 1.5266e-01, 7.2282e-01, -5.1837e-01),
    5: (0.0, 6.2604e-02, 2.4834e-01, -3.5462e-01, 4.6243e-02, 2.5125e-02, 0.0, 0.0),
    6: (2.992, -1.8799e-02, -2.8246e-02, -4.0581e-02, -6.7359e-02, 7.1519e-02, 3.5145e-02, -1.1609e-01),
    7: (0.0, -7.2408e-02, 2.5183e-02, -1.7889e-01, 1.4875e-01, -3.7095e-03, -6.5587e-02, 0.0),
    8: (0.0, -9.8799e-02, -7.3664e-03, -7.5548e-02, 6.8167e-03, 2.5466e-02, -6.4045e-02, 5.2496e-02),
    9: (4.5963, -4.9471e-02, 3.3299e-02, 1.0017e-02, -2.3284e-02, 6.7225e-03, 1.0754e-02, -1.1479e-03),
    10: (-4.4775, -5.7175e-02, 2.2698e-02, -3.6474e-02, 1.2397e-02, 1.089e-02, -9.147e-03, 4.8998e-04),
    11: (-4.351, 2.018e-05, -3.1099e-02, 6.5546e-03, 1.5479e-03, 1.1321e-03, 5.5216e-04, -1.9146e-04),
    12: (-25.311, -1.0861e-01, 1.5375e-02, 7.3689e-04, 2.4936e-04, -3.4917e-05, -2.7054e-05, 4.0825e-06),
    13: (-8.9464, -4.7545e-02, 9.6727e-03, -1.6476e-03, 1.1977e-04, -1.287e-06, -3.6749e-07, 6.1914e-09),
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
