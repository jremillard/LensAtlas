"""US11333853B2/embodiment-3: wide-angle lens, 6 elements, 3.765 mm, f/1.75. RayOptics 0.9.12.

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
EPD = 3.765 / 1.75
HALF_FIELD = 46.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.372, None),  # 1: stop
    (2.443, 0.388, (1.5467, 55.82)),
    (2.617, 0.643, None),
    (-1.32, 0.263, (1.6781, 19.39)),
    (-1.443, 0.105, None),  # 5
    (2.046, 0.536, (1.5467, 55.82)),
    (-3.493, 0.124, None),
    (-2.375, 0.196, (1.6516, 22.54)),
    (9.782, 0.247, None),
    (1.011, 0.281, (1.6464, 23.54)),  # 10
    (0.979, 1.103, None),
    (1.364, 0.64, (1.5467, 55.82)),
    (1.451, 0.853, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.153, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (3.3284, 1.2578e-01, -2.0947e-01, 2.8671e-01, -1.9602e-01, -2.4093e-02, 7.1035e-02, 6.0326e-03, -2.6674e-02, 1.2929e-02),
    3: (-10.346, -9.1244e-03, 2.3493e-01, -5.4194e-01, 6.5937e-01, -3.9186e-01, 1.7509e-01, -1.8789e-01, 1.9417e-02, 1.1992e-01),
    4: (-13.679, -3.6964e-01, 4.3841e-01, -6.0023e-01, 8.1105e-01, -9.8111e-01, 1.0351e+00, -5.486e-01, 1.1083e-01, -2.0862e-02),
    5: (-5.0748, -6.2625e-02, 3.8283e-02, -2.6685e-01, 7.661e-01, -1.2122e+00, 1.2133e+00, -6.1258e-01, 1.5041e-01, -2.9269e-02),
    6: (-35.411, -1.329e-01, -1.0363e-02, 1.513e-01, -6.7854e-01, 1.6975e+00, -2.1322e+00, 1.3687e+00, -4.0372e-01, 3.607e-02),
    7: (-8.3673, -1.9034e-01, 2.6763e-01, -9.5336e-02, -3.5526e-01, 7.1358e-01, -7.1522e-01, 3.975e-01, -1.0927e-01, 1.1401e-02),
    8: (-36.111, 5.9902e-03, 2.0646e-01, -2.7191e-01, 2.1112e-01, -1.323e-01, 5.9685e-02, -1.7571e-02, 3.7396e-03, -5.2163e-04),
    9: (26.074, -3.1881e-02, 3.1621e-02, 1.6991e-02, -4.4313e-02, 3.1586e-02, -1.5143e-02, 4.8455e-03, -7.0065e-04, 2.5072e-06),
    10: (-7.5928, 3.0606e-02, -8.586e-02, 8.8336e-02, -6.1751e-02, 2.8123e-02, -8.0516e-03, 1.383e-03, -1.2939e-04, 4.9302e-06),
    11: (-9.8415, 3.4589e-02, -5.2005e-02, 4.0957e-02, -2.2853e-02, 8.4331e-03, -1.9924e-03, 2.8984e-04, -2.3597e-05, 8.1858e-07),
    12: (-6.0722, -2.7184e-02, -3.0144e-04, -4.6776e-03, 2.5702e-03, -5.8966e-04, 8.7602e-05, -8.9918e-06, 2.6871e-07, 2.3091e-08),
    13: (-0.9166, -1.0951e-01, 3.1154e-02, -9.8597e-03, 2.3768e-03, -3.9871e-04, 4.5731e-05, -3.5055e-06, 1.6362e-07, -3.5419e-09),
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
