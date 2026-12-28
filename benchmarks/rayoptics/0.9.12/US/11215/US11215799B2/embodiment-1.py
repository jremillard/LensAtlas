"""US11215799B2/embodiment-1: miniature camera lens, 6 elements, 3.843 mm, f/2.03. RayOptics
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
EPD = 3.843 / 2.03
HALF_FIELD = 40.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.741, 0.24, (1.5449, 55.93)),
    (1.882, 0.09, None),
    (2.649, 0.667, (1.5449, 55.93)),
    (-4.175, 0.038, None),  # 5
    (4.54, 0.22, (1.6713, 19.24)),
    (1.937, 0.533, None),
    (10.092, 0.315, (1.651, 21.51)),
    (6.435, 0.389, None),
    (8.439, 0.605, (1.5449, 55.93)),  # 10
    (-1.204, 0.224, None),
    (-2.686, 0.517, (1.5449, 55.93)),
    (1.542, 0.744, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.822, -1.0039e-02, -3.4035e-02, -4.7791e-03, -2.262e-02, -1.3511e-02, 3.9352e-02, -1.5339e-02),
    3: (-1.9976, -1.2447e-02, -2.4555e-02, -4.3052e-02, -2.1831e-03, 1.5023e-02, 2.6848e-03, -1.1167e-03),
    4: (-0.041466, 8.7797e-03, 7.2027e-04, -5.4587e-03, 1.7306e-03, 7.6087e-04, 1.7553e-03, -2.399e-03),
    5: (-62.787, -3.5908e-02, -1.745e-02, 2.914e-02, 5.8534e-04, -8.5653e-03, -6.0987e-03, 2.9519e-03),
    6: (0.0, -6.432e-02, 1.8281e-03, 1.0304e-02, -4.8498e-03, 3.9937e-04, 4.9437e-03, -2.4708e-03),
    7: (-9.8725, 2.5582e-02, 2.5311e-03, -6.4087e-03, 2.0955e-03, 7.8785e-03, -3.9394e-03, 2.4792e-03),
    8: (0.0, -1.4656e-01, 4.5676e-02, 2.0775e-03, -1.5091e-02, -3.3065e-04, 5.5056e-03, -2.6816e-03),
    9: (0.0, -1.8528e-01, 5.3834e-02, -1.1061e-02, -1.3615e-03, 1.1003e-03, 2.5499e-04, -3.8358e-05),
    10: (0.0, -7.7285e-02, -3.943e-03, 3.1369e-03, 2.785e-04, 6.7234e-05, 2.2981e-05, -1.1803e-05),
    11: (-4.2051, -2.8933e-02, 1.5555e-02, -2.7325e-04, -2.9499e-04, -4.0836e-05, -4.0611e-07, 3.0677e-06),
    12: (0.0, 1.2957e-02, 3.4954e-03, 1.2295e-04, -3.0339e-05, -7.2393e-06, -6.7068e-07, 2.4826e-07),
    13: (-9.8797, -2.836e-02, 4.7581e-03, -6.1285e-04, 1.7285e-05, 2.5376e-06, -6.1674e-08, -1.474e-08),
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
