"""US11262550B2/embodiment-1: miniature camera lens, 6 elements, 3.611 mm, f/1.79. RayOptics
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
EPD = 3.611 / 1.79
HALF_FIELD = 38.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.244, None),  # 1: stop
    (1.989, 0.566, (1.5444, 55.82)),
    (3.011, 0.228, None),
    (10.215, 0.22, (1.67, 19.39)),
    (2.326, 0.026, None),  # 5
    (2.715, 0.514, (1.5444, 55.82)),
    (-12.717, 0.06, None),
    (1.659, 0.23, (1.615, 25.92)),
    (1.962, 0.48, None),
    (4.447, 1.1, (1.5444, 55.82)),  # 10
    (-23.724, 0.572, None),
    (2.355, 0.528, (1.5346, 55.69)),
    (1.227, 0.577, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.033, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.53718, -5.4979e-03, 9.3935e-02, -3.3483e-01, 7.2657e-01, -9.5174e-01, 7.5327e-01, -3.4533e-01, 8.3313e-02, -8.1425e-03),
    3: (5.8271, -3.2493e-02, -1.0855e-01, 6.9558e-01, -2.2609e+00, 4.1971e+00, -4.6678e+00, 3.0348e+00, -1.061e+00, 1.5442e-01),
    4: (-0.94287, -2.3967e-01, 5.1579e-01, -9.1909e-01, 1.0457e+00, -5.0292e-01, -2.4217e-01, 4.0812e-01, -1.7452e-01, 2.531e-02),
    5: (-0.99405, -4.4731e-01, 5.8615e-01, 1.5077e+00, -9.1145e+00, 2.0293e+01, -2.545e+01, 1.899e+01, -7.9638e+00, 1.4605e+00),
    6: (4.6015, -2.9579e-01, 1.4334e-01, 2.473e+00, -1.0922e+01, 2.259e+01, -2.7655e+01, 2.0646e+01, -8.7927e+00, 1.6465e+00),
    7: (101.2, -2.1271e-01, 6.6313e-01, -1.5056e+00, 2.5687e+00, -3.4987e+00, 3.3516e+00, -2.007e+00, 6.5707e-01, -8.7604e-02),
    8: (-1.4723, -2.8427e-01, 6.0241e-01, -1.1131e+00, 1.6112e+00, -1.746e+00, 1.2742e+00, -5.7927e-01, 1.4811e-01, -1.6312e-02),
    9: (-3.0059, -7.0366e-02, -2.5482e-02, 1.972e-01, -2.9192e-01, 1.9259e-01, -6.1656e-02, 7.3422e-03, 5.6943e-04, -1.555e-04),
    10: (5.2962, -2.8246e-03, 7.8434e-03, -5.4512e-02, 6.0287e-02, -3.6134e-02, 1.1859e-02, -2.1068e-03, 1.907e-04, -6.9091e-06),
    11: (75.714, 2.8221e-02, 3.4642e-02, -4.4405e-02, 2.7748e-02, -1.1164e-02, 2.908e-03, -4.6703e-04, 4.1752e-05, -1.5787e-06),
    12: (-0.46551, -2.0877e-01, 1.092e-01, -5.5299e-02, 2.0646e-02, -4.9168e-03, 7.2254e-04, -6.3427e-05, 3.0476e-06, -6.1616e-08),
    13: (-0.99863, -2.2178e-01, 1.079e-01, -4.0424e-02, 1.0517e-02, -1.824e-03, 2.0397e-04, -1.398e-05, 5.2865e-07, -8.3782e-09),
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
