"""US11333852B2/embodiment-3: miniature camera lens, 6 elements, 3.974 mm, f/1.75. RayOptics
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
EPD = 3.974 / 1.75
HALF_FIELD = 44.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.362, None),  # 1: stop
    (1.679, 0.314, (1.5467, 55.82)),
    (1.855, 0.307, None),
    (7.813, 0.186, (1.6781, 19.39)),
    (4.379, 0.049, None),  # 5
    (2.706, 0.529, (1.5467, 55.82)),
    (-9.58, 0.404, None),
    (-5.722, 0.234, (1.6516, 22.54)),
    (37.457, 0.421, None),
    (1.66, 0.509, (1.6464, 23.54)),  # 10
    (1.494, 0.518, None),
    (1.397, 1.066, (1.5467, 55.82)),
    (1.664, 0.747, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.144, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.49522, -4.6226e-04, -1.2676e-01, 2.5334e-01, -3.3591e-01, 1.9254e-01, 2.4367e-02, -9.9017e-02, 4.7932e-02, -7.4223e-03),
    3: (-22.686, 2.9482e-01, -3.2166e-01, 5.4592e-02, 3.1615e-01, -4.2026e-01, 2.4705e-01, -9.9841e-02, 3.944e-02, -9.3095e-03),
    4: (-16.739, -6.4994e-02, 1.1902e-01, -1.7425e-01, 2.3954e-01, -5.6566e-01, 9.8657e-01, -8.7913e-01, 3.8217e-01, -6.5526e-02),
    5: (-143.18, 8.1629e-02, -7.2116e-02, -2.5621e-01, 8.0893e-01, -1.2004e+00, 1.1316e+00, -6.5034e-01, 2.0351e-01, -2.6962e-02),
    6: (-72.332, 2.7119e-01, -4.9676e-01, 6.7098e-01, -1.0961e+00, 1.7852e+00, -1.9929e+00, 1.3075e+00, -4.4874e-01, 6.1082e-02),
    7: (-622.88, -1.267e-01, 1.3816e-01, -3.8288e-02, -3.4109e-01, 7.15e-01, -7.0501e-01, 3.9187e-01, -1.167e-01, 1.4252e-02),
    8: (1.1321, -1.4023e-01, 1.7043e-02, 6.6173e-02, 8.0702e-03, -5.9539e-02, 6.3492e-02, -4.1871e-02, 1.5805e-02, -2.648e-03),
    9: (311.67, -1.8667e-01, 1.0664e-01, 5.1454e-03, -3.0538e-02, 3.0671e-02, -1.5391e-02, 2.6389e-03, 1.8571e-04, -8.2844e-05),
    10: (-24.171, 9.0077e-02, -1.262e-01, 1.0454e-01, -6.4734e-02, 2.8349e-02, -8.1875e-03, 1.4263e-03, -1.2748e-04, 3.7195e-06),
    11: (-18.51, 3.7202e-02, -5.2809e-02, 4.0896e-02, -2.2826e-02, 8.421e-03, -1.9832e-03, 2.8739e-04, -2.3445e-05, 8.2364e-07),
    12: (-4.0672, -5.0649e-02, 1.7867e-02, -6.8975e-03, 2.1059e-03, -5.2767e-04, 9.2699e-05, -9.4073e-06, 4.2993e-07, -3.7037e-09),
    13: (-1.5869, -8.1364e-02, 3.2098e-02, -1.034e-02, 2.4242e-03, -4.0547e-04, 4.6183e-05, -3.3657e-06, 1.4062e-07, -2.5555e-09),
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
