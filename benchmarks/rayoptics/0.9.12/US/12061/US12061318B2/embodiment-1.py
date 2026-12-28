"""US12061318B2/embodiment-1: miniature camera lens, 6 elements, 7.118 mm, f/1.89. RayOptics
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
EPD = 7.118 / 1.89
HALF_FIELD = 24.24

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.917, None),  # 1: stop
    (2.198, 1.041, (1.5444, 55.82)),
    (27.442, 0.02, None),
    (3.401, 0.272, (1.661, 20.53)),
    (1.936, 0.594, None),  # 5
    (3.544, 0.48, (1.5444, 55.82)),
    (6.233, 0.66, None),
    (5.205, 0.25, (1.661, 20.53)),
    (4.072, 0.774, None),
    (-13.854, 0.659, (1.5444, 55.82)),  # 10
    (3.757, 0.242, None),
    (7.618, 0.871, (1.661, 20.53)),
    (74.835, 0.613, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.315, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.19977, 1.6747e-03, -4.7377e-04, 3.5663e-04, -5.2443e-04, 4.4975e-04, -2.5051e-04, 8.0047e-05, -1.3818e-05, 9.2153e-07),
    3: (-99.0, 1.9815e-02, -1.2545e-02, 9.9088e-03, -6.614e-03, 3.2798e-03, -1.1404e-03, 2.5121e-04, -3.0997e-05, 1.6073e-06),
    4: (-3.3906, -2.7249e-02, 1.9859e-02, -5.3974e-03, -9.1922e-05, 1.4839e-03, -9.7452e-04, 2.986e-04, -4.3327e-05, 2.3386e-06),
    5: (-0.40103, -5.786e-02, 4.1706e-02, -2.0918e-02, 1.2649e-02, -6.0262e-03, 2.2986e-03, -7.3108e-04, 1.6504e-04, -1.9866e-05),
    6: (3.6343, -7.0902e-03, 8.104e-03, -9.228e-03, 1.6765e-02, -1.673e-02, 1.0345e-02, -3.7075e-03, 6.733e-04, -3.8035e-05),
    7: (11.545, -1.8499e-02, 1.0686e-02, -2.3333e-02, 4.7332e-02, -6.0321e-02, 4.8565e-02, -2.3896e-02, 6.5986e-03, -7.8146e-04),
    8: (-62.039, -4.3504e-02, -5.6342e-02, 3.5623e-02, -1.365e-02, -1.6849e-02, 3.0475e-02, -2.2079e-02, 7.927e-03, -1.1335e-03),
    9: (-58.822, 1.8099e-02, -1.5023e-01, 2.1485e-01, -2.5186e-01, 2.1864e-01, -1.3047e-01, 5.0325e-02, -1.1225e-02, 1.1105e-03),
    10: (-98.911, -9.1205e-02, 3.0274e-02, -3.1193e-02, 9.3886e-03, 1.3178e-02, -2.0437e-02, 1.2343e-02, -3.6215e-03, 4.289e-04),
    11: (-20.432, -6.0855e-02, 4.0025e-02, -3.2601e-02, 1.9408e-02, -8.4119e-03, 2.4611e-03, -4.4722e-04, 4.489e-05, -1.8837e-06),
    12: (7.5492, -6.2428e-02, 3.1848e-02, -1.6253e-02, 6.9926e-03, -2.5463e-03, 6.7881e-04, -1.1458e-04, 1.0625e-05, -4.0837e-07),
    13: (-99.0, -3.8144e-02, 1.031e-02, -3.7801e-03, 1.3991e-03, -3.965e-04, 7.4382e-05, -8.3699e-06, 4.8511e-07, -1.0159e-08),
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
