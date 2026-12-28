"""US10558016B2/embodiment-1: miniature camera lens, 6 elements, 3.732 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.732 / 2.2
HALF_FIELD = 38.44

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (3.115, 0.235, (1.5352, 56.09)),
    (1.997, 0.07, None),
    (1.149, 0.2, (1.5533, 71.68)),
    (1.679, 0.217, None),  # 5
    (2.365, 0.332, (1.6713, 19.24)),
    (1.537, 0.103, None),
    (4.637, 0.846, (1.5352, 56.09)),
    (-2.051, 0.691, None),
    (-3.877, 0.253, (1.8513, 40.1)),  # 10
    (-3.126, 0.603, None),
    (2.296, 0.513, (1.5352, 56.09)),
    (1.137, 0.43, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.84382, -3.0025e-02, 1.8076e-01, -1.6721e-01, 6.1808e-02, 1.1221e-01, 1.2847e-02, -2.8484e-02),
    3: (-22.833, -1.4384e-01, 1.5849e-01, 2.1978e-01, -3.0878e-01, 2.0048e-03, 1.6512e-01, 2.3321e-01),
    4: (-0.0013691, -3.9742e-01, 1.6998e-01, -2.3192e-01, -1.9013e-01, 1.3265e-01, 2.6767e-01, -1.3912e-01),
    5: (0.18014, 5.5607e-02, -2.4278e-01, 2.5448e-03, 2.3127e-02, 2.199e-02, -4.5173e-02, -2.2376e-02),
    6: (0.6774, -2.3724e-01, 1.5012e-01, -5.1273e-03, -1.3258e-02, -3.3968e-02, -2.8255e-02, 3.6001e-03),
    7: (0.027767, -2.4028e-01, 1.1175e-01, -4.4345e-02, -5.6191e-03, -5.5162e-03, 1.117e-03, 1.7233e-03),
    8: (-0.64431, 4.9483e-02, -8.8882e-03, -1.9901e-02, 3.0795e-05, 4.7555e-03, 9.4995e-04, -7.5955e-04),
    9: (-0.74955, -1.0249e-02, 5.0975e-03, -3.541e-03, 1.3885e-03, 1.3465e-03, 3.659e-04, -7.1995e-05),
    10: (-26.77, -1.4757e-02, 3.2462e-03, 1.0202e-03, -4.969e-04, -3.3268e-04, -4.314e-05, 8.0875e-05),
    11: (-0.30645, 2.9364e-02, -3.911e-03, 3.9067e-03, -4.0668e-04, 1.883e-07, 2.6599e-05, -3.8584e-06),
    12: (-15.763, -1.3466e-01, 2.5306e-02, -5.4782e-04, -1.6023e-04, -8.9602e-06, 9.9841e-06, -1.5261e-06),
    13: (-4.4733, -6.2277e-02, 1.3332e-02, -1.4351e-03, -4.3467e-05, 1.6246e-05, 5.5821e-08, -1.0479e-07),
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
