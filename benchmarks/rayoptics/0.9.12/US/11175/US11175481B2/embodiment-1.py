"""US11175481B2/embodiment-1: miniature camera lens, 6 elements, 3.324 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.324 / 2.2
HALF_FIELD = 41.805

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.567, 0.229, (1.671, 19.243)),
    (1.197, 0.135, None),
    (1.598, 0.235, (1.545, 55.987)),
    (2.098, 0.101, None),  # 5
    (1.86, 0.483, (1.497, 81.615)),
    (17.571, 0.387, None),
    (-10.896, 0.332, (1.535, 56.093)),
    (-2.259, 0.508, None),
    (-0.754, 0.228, (1.893, 20.362)),  # 10
    (-1.016, 0.03, None),
    (1.278, 0.847, (1.535, 56.093)),
    (1.18, 0.876, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.0243, -1.0627e-01, 2.1393e-01, -2.4432e-01, 1.6411e-02, 2.8227e-01, 1.8003e-01, -4.6216e-01),
    3: (-2.1923, -1.1457e-01, 2.7611e-01, -8.2211e-02, -4.7477e-01, 3.1057e-01, 8.8922e-01, -7.8348e-01),
    4: (-0.073559, -2.4685e-01, 3.119e-01, -2.8818e-01, -2.8391e-01, -8.5833e-02, 6.5022e-02, 7.4464e-01),
    5: (-28.515, 9.4532e-02, 6.9584e-03, -1.8791e-01, 3.259e-01, -2.2027e-01, -1.1555e+00, 1.6031e+00),
    6: (-3.0155, -1.0819e-01, 2.6613e-01, -1.9709e-01, -7.9698e-02, 7.9617e-02, -3.3155e-02, -3.2882e-03),
    7: (-120.15, -1.2083e-01, -2.5137e-02, -6.4137e-02, 1.4235e-02, -1.4778e-02, -2.5246e-02, -1.7922e-02),
    8: (-8.3279, -1.6251e-01, -7.9165e-03, -4.6256e-02, 9.0759e-03, 3.5692e-02, 3.9589e-02, -1.1592e-02),
    9: (2.5164, -8.4696e-02, 4.0965e-02, 4.6232e-03, -8.911e-03, 3.6561e-02, 4.3176e-02, -2.4179e-02),
    10: (-4.153, -3.1463e-02, -5.9518e-03, -1.3185e-02, 1.2905e-02, -6.3339e-04, -5.2309e-03, 1.7793e-03),
    11: (-3.9844, -2.2492e-03, -1.5895e-02, 2.1462e-03, 1.129e-03, 4.979e-04, 4.8453e-04, 2.0929e-04),
    12: (-7.8272, -1.1391e-01, 1.2019e-02, 1.2926e-03, 2.703e-04, -2.1823e-06, -2.1847e-05, 9.6427e-07),
    13: (-4.2866, -5.7337e-02, 1.2496e-02, -1.8866e-03, 1.0771e-04, 4.1568e-07, -9.8271e-08, -5.8407e-08),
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
