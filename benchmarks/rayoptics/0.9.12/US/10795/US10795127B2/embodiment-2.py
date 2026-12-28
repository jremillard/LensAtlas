"""US10795127B2/embodiment-2: miniature camera lens, 6 elements, 4.044 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.044 / 2
HALF_FIELD = 40.97

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.163, None),  # 1: stop
    (2.979, 0.243, (1.5033, 38)),
    (3.622, 0.046, None),
    (2.985, 0.645, (1.683, 55.9)),
    (15.464, 0.039, None),  # 5
    (5.168, 0.249, (1.71, 23.5)),
    (2.741, 0.266, None),
    (7.079, 0.468, (1.71, 55.8)),
    (-11.945, 0.517, None),
    (-3.854, 0.289, (1.6232, 21.4)),  # 10
    (-9.118, 0.403, None),
    (1.658, 0.918, (1.5853, 55.7)),
    (1.430748, 0.511, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.504, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.9276, 1.7491205e-02, 7.21157e-04, -1.7767864e-02, 1.1545311e-02, -1.0380593e-02, 4.308664e-03, -1.435027e-03),
    3: (7.9346, 1.1939991e-02, -4.3149419e-02, 3.4884898e-02, 3.261865e-03, -1.4351624e-02, 2.506298e-03, -4.035901e-03),
    4: (1.1067, 1.2793029e-02, -3.5569695e-02, 7.467149e-03, 4.0000331e-02, -2.7813404e-02, -1.494591e-03, 1.501186e-03),
    5: (-164.13, -3.7704778e-02, 1.4728202e-02, -1.3301015e-01, 7.1804685e-02, 1.5495705e-02, -1.3338654e-02, 8.8352e-04),
    6: (0.076024, -1.275306e-01, -3.82357e-04, -3.9769817e-02, -3.387677e-02, 8.698492e-02, -3.1243338e-02, 1.758881e-03),
    7: (-10.587, -3.464754e-02, 2.2136472e-02, -1.3232742e-01, 1.9800965e-01, -1.2984569e-01, 3.1636754e-02, -4.85449e-05),
    8: (-43.325, -5.804022e-03, -1.9470702e-02, 6.561118e-02, -5.6339749e-02, -1.906965e-03, 2.4834596e-02, -9.666695e-03),
    9: (-225.66, -5.49284e-04, -7.3992664e-02, 1.2645829e-01, -9.6854653e-02, 4.2237491e-02, -6.757718e-03, -3.0909e-04),
    10: (-23.889, 1.4046571e-01, -2.9000278e-01, 3.9334249e-01, -4.387752e-01, 3.0504462e-01, -1.1594122e-01, 1.8012643e-02),
    11: (-947.44, -8.2247869e-02, 2.0020739e-01, -2.6258026e-01, 1.7478057e-01, -6.5098577e-02, 1.27e-02, -9.95e-04),
    12: (-4.55, -8.2247869e-02, 2.7832423e-02, -3.679877e-03, 2.57875e-05, 4.98e-05, 3.51e-06, -1.12e-06),
    13: (-3.5563, -1.2350146e-01, 1.7772789e-02, -2.701161e-03, 1.75829e-04, 2.4e-06, -6.54e-07, 1.73e-09),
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
