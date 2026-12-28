"""US11480772B2/embodiment-3: miniature camera lens, 5 elements, 3.217 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.217 / 2.2
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.235, None),  # 1: stop
    (1.125, 0.685, (1.5444, 55.82)),
    (6.178, 0.044, None),
    (11.228, 0.219, (1.67, 19.39)),
    (3.27, 0.244, None),  # 5
    (-10.007, 0.282, (1.67, 19.39)),
    (-27.353, 0.212, None),
    (-11.494, 0.816, (1.5444, 55.82)),
    (-0.917, 0.193, None),
    (-1.29, 0.251, (1.5438, 56.03)),  # 10
    (2.109, 0.256, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.374, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.013851, -2.654e-02, 2.3007e-01, -1.4536e+00, 4.5378e+00, -7.6931e+00, 7.3015e+00, -6.5318e+00, 6.3885e+00, -2.6154e+00),
    3: (-144.64, -3.3608e-02, -6.5822e-01, 4.5408e+00, -1.6844e+01, 3.2147e+01, -3.6411e+01, 3.1362e+01, -1.0452e+01, -5.8946e+00),
    4: (181.64, -9.402e-02, 3.139e-01, -1.7587e-01, -7.8857e-01, 8.3379e-01, -2.8721e+00, 1.3254e+01, 2.9811e+00, -1.8504e+01),
    5: (21.498, -1.1077e-01, 2.2925e+00, -2.0349e+01, 1.1035e+02, -3.4682e+02, 5.8501e+02, -3.866e+02, -1.7936e+02, 2.9316e+02),
    6: (-268.47, -4.2224e-01, 1.2383e+00, -1.1035e+01, 5.9514e+01, -1.848e+02, 3.0588e+02, -2.2181e+02, 2.0045e+01, -2.0192e+01),
    7: (755.85, -3.2132e-01, 1.2726e-01, 8.1662e-01, -3.822e+00, 8.85e+00, -9.5421e+00, 3.7355e+00, 1.9465e-01, -1.7165e-01),
    8: (75.215, -2.4072e-01, 2.1134e-01, -4.4064e-01, 7.5947e-01, -4.9083e-01, 1.276e-01, -3.5268e-02, -3.3599e-03, 1.0338e-02),
    9: (-0.92555, 4.1135e-01, -5.6546e-01, 6.7238e-01, -4.9264e-01, 2.0889e-01, -4.713e-02, 4.6812e-03, -1.5104e-04, -1.088e-05),
    10: (-7.6159, -7.0837e-02, 7.0682e-02, -2.2114e-02, 4.0913e-03, -9.8177e-04, 2.6888e-04, -3.1524e-05, -7.9634e-07, 2.7597e-07),
    11: (-17.05, -1.099e-01, 8.758e-02, -5.5131e-02, 2.109e-02, -4.7891e-03, 6.4066e-04, -4.4545e-05, 4.8183e-07, 1.2736e-07),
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
