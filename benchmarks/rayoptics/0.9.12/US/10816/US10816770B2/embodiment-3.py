"""US10816770B2/embodiment-3: miniature camera lens, 6 elements, 3.706 mm, f/2.05. RayOptics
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
EPD = 3.706 / 2.05
HALF_FIELD = 38.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.877, 0.215, (1.9591, 17.47)),
    (1.335, 0.035, None),
    (1.339, 0.533, (1.5445, 55.99)),
    (11.313, 0.188, None),  # 5
    (2.264, 0.231, (1.6613, 20.37)),
    (2.81, 0.476, None),
    (-4.388, 0.362, (1.7725, 49.6)),
    (-2.469, 0.425, None),
    (-0.998, 0.23, (1.6713, 19.24)),  # 10
    (-1.273, 0.035, None),
    (1.877, 0.835, (1.5352, 56.09)),
    (1.247, 0.825, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.44603, -1.179e-01, 3.4429e-02, -1.9417e-02, -1.1342e-02, -1.3908e-02, 6.875e-02, -4.1233e-02),
    3: (-2.8003, -1.5146e-01, 1.6385e-01, -6.5253e-02, -2.0343e-01, 1.447e-01, 2.8039e-01, -2.5015e-01),
    4: (0.53474, -2.747e-01, 2.5965e-01, -2.1072e-01, -1.5931e-01, 1.4837e-01, 2.0643e-01, -2.0705e-01),
    5: (0.0, -1.4425e-01, 1.1968e-01, -8.4868e-02, -3.1832e-02, 4.2077e-02, -2.7368e-02, 4.5553e-02),
    6: (-4.4017, -2.002e-01, -1.9665e-02, -1.7867e-02, 9.1923e-02, -2.4371e-02, -1.9552e-01, 2.1059e-01),
    7: (-9.7284, -1.2142e-01, -1.1157e-01, 2.5945e-02, 1.1996e-01, -1.115e-01, -1.0637e-01, 1.4253e-01),
    8: (0.0, -1.5531e-01, -3.3146e-02, -6.908e-02, -8.7667e-03, 6.1388e-03, 3.6697e-02, 2.7847e-02),
    9: (2.84, -1.2089e-01, 2.1251e-02, -1.0144e-03, -1.343e-02, 8.3354e-03, 1.2104e-02, 5.3674e-03),
    10: (-6.0795, -5.2907e-02, 1.5948e-02, -8.0561e-03, 5.545e-03, -2.4265e-03, -4.41e-03, 1.3899e-03),
    11: (-5.6495, 3.2504e-02, -1.3971e-02, 2.3072e-03, -2.6981e-04, -1.2467e-04, 1.8152e-04, -6.9623e-05),
    12: (-17.127, -1.3623e-01, 2.9808e-02, 7.8944e-04, -2.1038e-05, -1.4031e-04, -4.1298e-05, 9.1159e-06),
    13: (-5.9952, -5.8293e-02, 1.4138e-02, -2.5704e-03, 1.9312e-04, 2.7692e-07, -8.5391e-07, 1.5052e-08),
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
