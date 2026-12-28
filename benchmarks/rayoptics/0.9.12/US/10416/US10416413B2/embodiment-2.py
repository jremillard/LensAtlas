"""US10416413B2/embodiment-2: miniature camera lens, 6 elements, 4.382 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.382 / 2.2
HALF_FIELD = 41.53

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.933, 0.474, (1.713, 53.87)),
    (6.931, 0.048, None),
    (6.762, 0.291, (1.6448, 22.44)),
    (3.137, 0.384, None),  # 5
    (-26.905, 0.725, (1.5439, 55.95)),
    (-5.264, 0.281, None),
    (-4.47, 0.299, (1.902, 25.1)),
    (-10.527, 0.315, None),
    (3.093, 0.613, (1.5352, 56.12)),  # 10
    (-9.385, 0.815, None),
    (-1.424, 0.25, (1.5352, 56.12)),
    (-10.654, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4696, 2.4128e-03, -4.8055e-03, -1.8662e-02, 6.4051e-04, -9.3623e-03, 5.2049e-03, -7.4901e-03),
    3: (13.68, -1.2973e-01, 9.0537e-02, -3.4325e-02, -3.3698e-02, 7.2476e-03, 4.4098e-03, -2.8908e-03),
    4: (29.75, -1.5478e-01, 1.8899e-01, -5.664e-02, -2.6305e-02, 7.8307e-03, 1.158e-02, -6.2377e-03),
    5: (5.5061, -3.3387e-02, 7.1694e-02, -2.7147e-02, 2.0782e-02, -3.124e-02, 4.3506e-02, -2.0938e-02),
    6: (0.0, -6.5905e-02, -1.2904e-02, -1.6409e-02, -1.3085e-02, 3.4588e-02, -1.7763e-02, 1.9692e-02),
    7: (-45.808, -7.6764e-02, -2.1038e-02, 9.473e-03, 6.3809e-03, -1.2935e-02, 9.4058e-03, -1.1372e-03),
    8: (-56.546, -1.2779e-01, 7.2315e-02, -1.3903e-02, -5.0474e-04, 2.45e-03, -1.2594e-03, 1.423e-04),
    9: (-89.347, -1.2029e-01, 5.9072e-02, -1.4149e-03, -2.165e-03, -3.2862e-04, 1.1371e-04, -5.6499e-07),
    10: (-8.6876, -6.4433e-02, 5.554e-03, -5.1921e-04, -9.5597e-04, 6.4298e-04, -1.8769e-04, 1.3373e-05),
    11: (0.0, 2.9805e-02, -2.9392e-02, 9.2833e-03, -1.6043e-03, 1.6246e-04, -1.7035e-05, 1.1634e-06),
    12: (-1.7206, 2.2149e-02, -1.5695e-02, 5.8182e-03, -9.9021e-04, 8.9648e-05, -4.2318e-06, 8.3694e-08),
    13: (-13.171, 4.6261e-03, -8.3039e-03, 2.6523e-03, -5.1175e-04, 5.272e-05, -2.6558e-06, 5.9635e-08),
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
