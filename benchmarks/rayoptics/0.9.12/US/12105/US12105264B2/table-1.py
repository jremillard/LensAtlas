"""US12105264B2/table-1: miniature camera lens, 5 elements, 2.873 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 2.873 / 2.43
HALF_FIELD = 44.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.036, None),  # 1: stop
    (2.251, 0.539, (1.5444, 55.82)),
    (-9.793, 0.316, None),
    (-86.255, 0.21, (1.661, 20.53)),
    (3.926, 0.098, None),  # 5
    (4.974, 0.331, (1.5661, 37.71)),
    (3.317, 0.211, None),
    (19.175, 0.6, (1.5444, 55.82)),
    (-0.843, 0.236, None),
    (4.275, 0.38, (1.5438, 56.03)),  # 10
    (0.722, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.423, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-3.9972, -4.3116e-02, -2.0386e-01, 9.375e+00, -1.4298e+02, 1.0484e+03, -4.3068e+03, 1.0082e+04, -1.2523e+04, 6.3682e+03),
    3: (171.15, -4.3602e-02, -4.0556e+00, 5.6427e+01, -4.5062e+02, 2.1645e+03, -6.3719e+03, 1.125e+04, -1.0924e+04, 4.4837e+03),
    4: (4964.7, -2.3654e-01, -6.0426e-01, -1.1139e+00, 3.553e+01, -2.0606e+02, 6.0354e+02, -9.7341e+02, 8.252e+02, -2.883e+02),
    5: (-40.218, -8.1485e-02, -4.3225e-01, 1.9611e+00, -1.9571e+00, -7.4294e+00, 2.7244e+01, -3.7731e+01, 2.5044e+01, -6.6584e+00),
    6: (-329.79, -7.6812e-03, -9.1999e-01, 2.1526e+00, 2.3652e+00, -1.8406e+01, 3.3852e+01, -3.0073e+01, 1.3516e+01, -2.5139e+00),
    7: (-34.94, -1.3877e-01, -5.6865e-01, 1.3583e+00, -1.1759e+00, -2.1146e+00, 7.8688e+00, -1.0354e+01, 6.4721e+00, -1.5641e+00),
    8: (117.24, 1.4218e-01, -4.8325e-01, 8.7468e-01, -1.6878e+00, 2.4735e+00, -2.3211e+00, 1.3215e+00, -4.1571e-01, 5.5251e-02),
    9: (-0.72481, 5.9916e-01, -1.0226e+00, 2.0769e+00, -3.1335e+00, 3.1731e+00, -2.0175e+00, 7.7073e-01, -1.6208e-01, 1.4487e-02),
    10: (-0.88869, -2.4357e-01, -4.8033e-02, 1.9811e-01, -1.5366e-01, 6.4158e-02, -1.5692e-02, 2.2358e-03, -1.7846e-04, 6.9235e-06),
    11: (-4.029, -1.961e-01, 1.3647e-01, -7.3401e-02, 3.0134e-02, -9.4147e-03, 2.1265e-03, -3.2126e-04, 2.8555e-05, -1.1139e-06),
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
