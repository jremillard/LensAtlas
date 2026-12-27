"""US11209617B1/embodiment-3: miniature camera lens, 6 elements, 5.486 mm, f/1.91. RayOptics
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
EPD = 5.486 / 1.91
HALF_FIELD = 39.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.597, None),  # 1: stop
    (1.998, 0.84, (1.5444, 55.82)),
    (10.785, 0.118, None),
    (5.952, 0.254, (1.67, 19.39)),
    (2.995, 0.417, None),  # 5
    (11.903, 0.4, (1.5346, 55.69)),
    (9.149, 0.179, None),
    (10.019, 0.41, (1.5661, 37.71)),
    (29.452, 0.356, None),
    (47.365, 1.369, (1.5444, 55.82)),  # 10
    (-2.985, 0.549, None),
    (-3.923, 0.612, (1.5346, 55.69)),
    (3.326, 0.46, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.325, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.77762, 1.0056e-02, 1.9485e-02, -3.9128e-02, 5.4572e-02, -4.9338e-02, 3.0141e-02, -1.2079e-02, 2.8632e-03, -3.023e-04),
    3: (0.0, -3.2854e-02, 5.7369e-02, -8.9257e-02, 1.298e-01, -1.3815e-01, 9.6929e-02, -4.2294e-02, 1.0407e-02, -1.1082e-03),
    4: (0.0, -8.2416e-02, 2.0183e-01, -4.4713e-01, 8.1932e-01, -1.0075e+00, 7.9131e-01, -3.8067e-01, 1.0217e-01, -1.1726e-02),
    5: (0.0, -4.7593e-02, 1.4154e-01, -3.237e-01, 6.8594e-01, -9.6045e-01, 8.631e-01, -4.7857e-01, 1.5001e-01, -2.0239e-02),
    6: (0.0, -7.0596e-02, 1.1046e-01, -3.0682e-01, 5.9012e-01, -7.4642e-01, 6.0034e-01, -2.8816e-01, 7.3642e-02, -7.2861e-03),
    7: (0.0, -1.1628e-01, 2.1357e-01, -4.7793e-01, 7.3897e-01, -7.5819e-01, 5.0508e-01, -2.0714e-01, 4.718e-02, -4.5414e-03),
    8: (0.0, -8.8135e-02, 3.6506e-02, 2.6189e-02, -7.6891e-02, 7.9067e-02, -4.1599e-02, 1.1744e-02, -1.6778e-03, 9.342e-05),
    9: (0.0, -6.5308e-02, -5.012e-03, 6.4972e-02, -8.4469e-02, 6.3088e-02, -2.7532e-02, 6.8841e-03, -9.1721e-04, 5.0632e-05),
    10: (0.0, -2.793e-02, -1.1033e-02, 1.7072e-02, -1.2361e-02, 6.2185e-03, -1.9442e-03, 3.5433e-04, -3.4759e-05, 1.4321e-06),
    11: (0.0, 1.9602e-02, -1.0154e-02, -1.7381e-03, 4.2375e-03, -2.0822e-03, 5.1358e-04, -6.7617e-05, 4.3623e-06, -9.9885e-08),
    12: (-1.0, -4.1735e-02, 2.6335e-04, -2.9724e-03, 5.1331e-03, -2.5177e-03, 6.0619e-04, -7.8705e-05, 5.3146e-06, -1.4732e-07),
    13: (-8.1411, -3.7383e-02, 8.2876e-03, -1.4225e-03, 2.1525e-04, -3.2074e-05, 3.7443e-06, -2.8022e-07, 1.168e-08, -2.0519e-10),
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
