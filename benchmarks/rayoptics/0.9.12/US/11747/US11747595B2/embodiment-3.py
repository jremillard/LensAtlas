"""US11747595B2/embodiment-3: miniature camera lens, 7 elements, 5.536 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.536 / 1.6
HALF_FIELD = 39.16

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.527, None),  # 1: stop
    (3.142, 0.796, (1.5444, 55.82)),
    (13.332, 0.087, None),
    (3.576, 0.301, (1.67, 19.39)),
    (3.028, 0.684, None),  # 5
    (-492.115, 0.324, (1.67, 19.39)),
    (7.857, 0.047, None),
    (11.738, 1.034, (1.5444, 55.82)),
    (-7.592, 0.396, None),
    (14.48, 0.417, (1.6153, 25.87)),  # 10
    (9.111, 0.221, None),
    (2.372, 0.648, (1.5444, 55.82)),
    (6.631, 0.931, None),
    (14.318, 0.54, (1.5661, 37.71)),
    (2.258, 0.446, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.39, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.12531, -7.1582e-04, 5.9161e-03, -1.0497e-02, 1.1375e-02, -7.5972e-03, 3.1602e-03, -7.9404e-04, 1.0939e-04, -6.2727e-06),
    3: (-3.7484, -3.1879e-02, 4.0154e-02, -3.4995e-02, 2.1895e-02, -9.6526e-03, 2.8847e-03, -5.4841e-04, 5.8264e-05, -2.3634e-06),
    4: (-10.595, -2.5973e-02, 3.0327e-02, -2.4906e-02, 1.273e-02, -3.087e-03, -4.7087e-04, 5.8799e-04, -1.6434e-04, 1.7033e-05),
    5: (-5.7995, -6.0545e-03, -3.1103e-03, 1.6555e-02, -3.0053e-02, 2.9982e-02, -1.8467e-02, 6.9432e-03, -1.4616e-03, 1.3301e-04),
    6: (31.356, -4.0858e-02, -4.1259e-03, -1.3042e-03, 1.1031e-02, -1.9135e-02, 1.5582e-02, -6.9776e-03, 1.6625e-03, -1.6464e-04),
    7: (-28.384, -9.3117e-03, -3.9852e-02, 4.3457e-02, -3.1644e-02, 1.6341e-02, -5.7442e-03, 1.2814e-03, -1.5856e-04, 7.9507e-06),
    8: (21.948, 1.4472e-02, -3.9592e-02, 3.3478e-02, -1.7279e-02, 6.3524e-03, -1.7e-03, 3.0865e-04, -3.2715e-05, 1.4956e-06),
    9: (9.1169, -1.1614e-02, -3.3959e-03, 1.9441e-03, -1.2781e-03, 1.0403e-03, -4.609e-04, 1.136e-04, -1.5646e-05, 9.8696e-07),
    10: (16.601, -2.6085e-02, 9.2416e-03, -3.9322e-03, -8.4998e-04, 1.2762e-03, -4.5182e-04, 7.9933e-05, -7.5615e-06, 3.1347e-07),
    11: (8.5207, -8.2152e-02, 2.737e-02, -4.0813e-03, -2.3566e-03, 1.5594e-03, -3.9087e-04, 4.9842e-05, -3.1682e-06, 7.8275e-08),
    12: (-3.008, -9.516e-03, -1.1999e-02, 6.8039e-03, -3.4953e-03, 1.2026e-03, -2.5521e-04, 3.1837e-05, -2.1134e-06, 5.7235e-08),
    13: (0.033751, 6.4404e-02, -4.0162e-02, 1.2102e-02, -2.4036e-03, 3.2866e-04, -3.055e-05, 1.8342e-06, -6.3727e-08, 9.6743e-10),
    14: (-22.373, -7.0314e-02, 1.2919e-02, 2.0051e-05, -2.9683e-04, 4.4678e-05, -3.1909e-06, 1.1972e-07, -2.089e-09, 9.4793e-12),
    15: (-4.9669, -4.814e-02, 1.2986e-02, -2.7004e-03, 4.2596e-04, -4.9856e-05, 4.0807e-06, -2.145e-07, 6.3992e-09, -8.1725e-11),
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
