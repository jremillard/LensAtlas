"""US11340432B2/embodiment-3: miniature camera lens, 7 elements, 3.877 mm, f/1.66. RayOptics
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
EPD = 3.877 / 1.66
HALF_FIELD = 40.98

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (2.517, 0.316, (1.5467, 55.82)),
    (8.386, 0.025, None),
    (8.546, 0.463, (1.5464, 55.93)),
    (-9.746, 0.062, None),  # 5
    (3.143, 0.152, (2.0302, 21.5)),
    (2.216, 0.471, None),
    (-21.37, 0.663, (1.7466, 49.3)),
    (-3.021, 0.201, None),
    (-1.422, 0.294, (1.6417, 23.97)),  # 10
    (-1.963, 0.223, None),
    (2.266, 0.523, (1.5464, 55.93)),
    (2.607, 0.528, None),
    (4.617, 0.667, (1.5371, 55.69)),
    (1.725, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.4256, -3.0041e-02, 7.8446e-03, -8.0474e-02, 8.6857e-02, -5.4814e-02, 2.1634e-02, -2.8449e-03, 2.3387e-04, -3.2409e-04),
    3: (-149.7, -1.1678e-02, -6.1478e-03, -2.4942e-03, 3.6834e-04, 1.0173e-03, 1.1644e-03, 8.7581e-04, 2.9457e-04, -3.4252e-04),
    4: (43.946, 7.2797e-03, 1.2867e-02, 8.3036e-03, -2.7527e-03, -5.4646e-03, -2.4849e-03, 1.3512e-03, 2.0661e-03, -5.4809e-04),
    5: (-430.66, -5.5015e-02, 1.2079e-01, -1.7444e-01, 1.1799e-01, -4.4493e-02, 1.1804e-02, -2.4659e-03, -1.4893e-03, 1.5185e-03),
    6: (-5.0292, -1.4181e-01, 2.4346e-01, -3.1675e-01, 2.8023e-01, -1.6366e-01, 5.6006e-02, -6.4497e-03, 1.2398e-03, -1.535e-03),
    7: (2.0279, -1.972e-01, 2.5182e-01, -3.8638e-01, 4.5055e-01, -3.6071e-01, 1.5628e-01, -2.289e-02, 1.2492e-03, -2.7959e-03),
    8: (1.5897, -5.6815e-02, 1.2419e-02, -3.3482e-02, 2.3747e-02, -1.5465e-02, 3.8399e-03, -1.0991e-05, 5.148e-04, 3.7889e-04),
    9: (1.9582, -7.9352e-02, 4.9561e-02, -6.0295e-02, 2.7596e-02, 1.1633e-02, -1.5847e-02, 4.7735e-03, 8.8614e-05, -2.5266e-04),
    10: (-0.51084, 6.8066e-02, 5.0051e-04, -9.9157e-02, 1.333e-01, -6.2386e-02, 1.0965e-02, -1.943e-04, 7.2179e-05, -9.1781e-05),
    11: (-0.048862, 8.6685e-02, -9.3639e-02, 7.591e-02, -3.6161e-02, 1.1841e-02, -1.7586e-03, 5.8686e-05, -5.7505e-05, 1.6483e-05),
    12: (-14.629, 7.1407e-02, -1.159e-01, 6.5309e-02, -2.8182e-02, 6.3253e-03, -4.9332e-04, -3.2324e-06, -5.6249e-07, 1.3014e-07),
    13: (-19.168, 5.1263e-02, -4.1915e-02, 8.6245e-03, -5.6464e-04, 1.3833e-05, -3.2257e-06, -3.2023e-08, 1.3947e-08, 2.7875e-09),
    14: (0.5173, -2.1474e-01, 8.0559e-02, -1.478e-02, 1.3995e-03, -3.9249e-05, -4.2155e-06, 2.8452e-07, 3.6025e-09, -2.684e-10),
    15: (-0.70362, -1.9129e-01, 8.075e-02, -2.7527e-02, 6.12e-03, -8.299e-04, 6.5102e-05, -2.8365e-06, 7.6749e-08, -1.7997e-09),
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
