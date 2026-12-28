"""US10816769B2/embodiment-3: miniature camera lens, 6 elements, 3.359 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.359 / 2.2
HALF_FIELD = 41.125

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.044, 0.215, (1.671, 19.243)),
    (1.352, 0.077, None),
    (2.202, 0.264, (1.903, 31.005)),
    (4.495, 0.071, None),  # 5
    (2.683, 0.448, (1.545, 55.987)),
    (-79.524, 0.461, None),
    (-5.977, 0.347, (1.535, 56.115)),
    (-2.176, 0.412, None),
    (-0.659, 0.259, (1.671, 19.243)),  # 10
    (-0.97, 0.03, None),
    (1.524, 0.982, (1.535, 56.115)),
    (1.554, 0.807, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.5593, -1.5422e-01, 1.6456e-01, -2.1388e-01, 1.5344e-01, 8.9438e-02, -8.6877e-02, -4.596e-02),
    3: (-3.12, -1.4905e-01, 2.5479e-01, -1.2493e-01, -4.296e-01, 1.8512e-01, 8.1532e-01, -7.2904e-01),
    4: (4.003, -1.2429e-01, 2.0745e-01, -2.3038e-01, -1.2274e-01, -8.5515e-02, -1.7484e-01, 3.6033e-01),
    5: (-127.55, 1.1091e-01, 1.6386e-02, 1.0726e-01, -2.1021e-01, -3.6575e-01, 1.0092e-01, 4.5217e-01),
    6: (3.9191, -9.3713e-02, 2.5944e-01, -3.0636e-01, -8.3213e-02, 1.0298e-01, 1.5959e-01, -2.3615e-01),
    7: (0.0, -8.9131e-02, -3.3821e-02, -5.2816e-02, 9.5213e-03, -2.6324e-02, 2.6634e-02, -7.9988e-02),
    8: (0.098221, -1.3618e-01, -6.4909e-02, -2.6655e-02, -3.1506e-02, 4.2455e-02, 3.3153e-02, 3.0407e-03),
    9: (2.603, -5.9011e-02, 7.2346e-03, -1.413e-02, -6.0665e-03, 3.3532e-02, 3.4299e-02, -1.7675e-02),
    10: (-3.1723, -7.5685e-02, -7.681e-03, -1.5752e-02, 1.0811e-02, 1.0818e-02, -1.8537e-03, -7.8252e-03),
    11: (-3.0514, -1.9138e-02, -1.3593e-02, 6.9308e-03, 2.5463e-03, 1.0856e-03, 7.4251e-04, -1.7576e-04),
    12: (-11.869, -1.1015e-01, 1.6305e-02, 6.5801e-04, 7.4986e-05, -1.6885e-05, -2.332e-05, 4.2153e-06),
    13: (-4.7658, -5.4704e-02, 1.2797e-02, -2.1799e-03, 1.6161e-04, 2.702e-07, -9.4251e-07, 2.5526e-08),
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
