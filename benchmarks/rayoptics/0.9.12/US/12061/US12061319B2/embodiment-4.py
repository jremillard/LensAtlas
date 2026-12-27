"""US12061319B2/embodiment-4: miniature camera lens, 8 elements, 6.767 mm, f/1.7. RayOptics 0.9.12.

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
EPD = 6.767 / 1.7
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.932, None),  # 1: stop
    (2.45, 1.087, (1.5444, 55.82)),
    (9.692, 0.04, None),
    (6.126, 0.27, (1.67, 19.39)),
    (3.644, 0.35, None),  # 5
    (10.306, 0.437, (1.5444, 55.82)),
    (50.601, 0.357, None),
    (-64.407, 0.35, (1.64, 23.53)),
    (594.182, 0.324, None),
    (41.236, 0.366, (1.6153, 25.94)),  # 10
    (22.443, 0.578, None),
    (17.612, 0.45, (1.5661, 37.71)),
    (16.844, 0.169, None),
    (4.009, 0.63, (1.5444, 55.82)),
    (12.626, 0.798, None),  # 15
    (-4.979, 0.445, (1.5444, 55.82)),
    (4.845, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.38, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.11258, 1.3224e-03, -1.2885e-03, 3.6904e-03, -4.529e-03, 3.2214e-03, -1.397e-03, 3.624e-04, -5.1869e-05, 3.1031e-06),
    3: (-42.869, -1.5223e-02, 3.2442e-02, -3.3115e-02, 2.2489e-02, -1.0382e-02, 3.1911e-03, -6.233e-04, 6.9393e-05, -3.3191e-06),
    4: (-3.7751, -3.0932e-02, 4.0842e-02, -3.9313e-02, 2.8418e-02, -1.4182e-02, 4.7772e-03, -1.0234e-03, 1.2498e-04, -6.5716e-06),
    5: (-3.2079, -5.6199e-03, 1.6162e-02, -1.6217e-02, 1.6807e-02, -1.333e-02, 7.9056e-03, -3.1149e-03, 7.2338e-04, -7.3788e-05),
    6: (26.799, -5.7492e-03, 3.4723e-03, -9.4118e-03, 1.3827e-02, -1.2372e-02, 7.2403e-03, -2.567e-03, 5.1347e-04, -4.3783e-05),
    7: (81.858, -4.9764e-03, -6.1368e-03, 1.7918e-02, -3.3968e-02, 3.8732e-02, -2.6751e-02, 1.116e-02, -2.5826e-03, 2.5627e-04),
    8: (-78.963, -2.1082e-02, -5.484e-03, 3.5453e-03, -1.0422e-02, 1.3334e-02, -1.0078e-02, 4.5207e-03, -1.1102e-03, 1.133e-04),
    9: (99.0, -1.8773e-02, -1.2965e-02, 3.1865e-02, -5.1259e-02, 4.6447e-02, -2.5743e-02, 8.6182e-03, -1.6016e-03, 1.2686e-04),
    10: (16.925, -3.9111e-02, 4.9726e-04, 9.6327e-03, -1.3156e-02, 9.1183e-03, -4.299e-03, 1.3093e-03, -2.2601e-04, 1.6599e-05),
    11: (-94.002, -3.8986e-02, 5.6695e-03, -2.9745e-03, 2.606e-03, -1.6853e-03, 5.8341e-04, -1.0322e-04, 8.9312e-06, -3.0162e-07),
    12: (-66.792, 3.5687e-03, -1.1895e-02, 1.9037e-03, 8.7254e-04, -7.0922e-04, 1.9729e-04, -2.6541e-05, 1.7504e-06, -4.5604e-08),
    13: (-73.726, -8.8066e-03, -1.9194e-02, 1.1554e-02, -3.8121e-03, 7.5847e-04, -9.0122e-05, 6.1753e-06, -2.2127e-07, 3.1143e-09),
    14: (-3.4537, -1.9673e-02, -1.563e-02, 6.8899e-03, -1.3817e-03, 1.6151e-04, -1.1426e-05, 4.7829e-07, -1.0795e-08, 9.9279e-11),
    15: (2.9068, 6.1122e-03, -1.6566e-02, 6.5825e-03, -1.4359e-03, 1.885e-04, -1.5297e-05, 7.5489e-07, -2.0803e-08, 2.4551e-10),
    16: (-11.733, -8.6546e-02, 3.5079e-02, -7.5909e-03, 9.9793e-04, -8.2929e-05, 4.3942e-06, -1.4433e-07, 2.6825e-09, -2.1592e-11),
    17: (-36.147, -5.6579e-02, 1.9972e-02, -4.1295e-03, 5.2578e-04, -4.2343e-05, 2.1493e-06, -6.6329e-08, 1.1333e-09, -8.2113e-12),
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
