"""US10649182B2/embodiment-1: miniature camera lens, 6 elements, 3.387 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.387 / 2.2
HALF_FIELD = 41.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.02, None),  # 1: stop
    (3.538, 0.2, (1.6713, 19.24)),
    (1.267, 0.043, None),
    (1.686, 0.243, (1.6713, 19.24)),
    (4.904, 0.03, None),  # 5
    (1.635, 0.594, (1.5445, 55.99)),
    (-100.53, 0.579, None),
    (-4.503, 0.337, (1.717, 47.94)),
    (-2.406, 0.36, None),
    (-0.788, 0.214, (1.6613, 20.37)),  # 10
    (-1.146, 0.03, None),
    (1.434, 0.91, (1.5352, 56.09)),
    (1.253, 0.861, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-96.79, -1.7714e-01, 2.7754e-01, -1.728e-01, -2.6354e-02, 4.8691e-02, 1.9915e-01, -2.1207e-01),
    3: (-8.8524, -3.3723e-01, 2.2972e-01, 2.3788e-01, -3.2741e-01, -1.302e-01, 1.9937e-01, -9.5827e-02),
    4: (2.0288, -2.904e-01, 6.5291e-02, -5.0645e-02, -5.2837e-02, -1.5385e-01, -3.4091e-01, 2.3723e-01),
    5: (-112.47, 1.9986e-01, 3.0728e-02, -3.7069e-01, 4.2799e-02, 1.903e-01, -7.5883e-02, 8.2619e-03),
    6: (1.1826, -1.279e-01, 1.5723e-01, -2.6814e-01, 1.6261e-02, 2.4943e-01, -1.8949e-01, 1.1439e-02),
    7: (-116.27, -8.0559e-02, -8.8336e-03, -2.4963e-02, -2.7888e-02, 9.2005e-02, -3.9053e-02, -1.4784e-02),
    8: (-9.4902, -1.1736e-01, -3.7614e-02, 4.0228e-03, 4.9478e-03, 4.6975e-02, 4.7197e-02, -5.7939e-02),
    9: (3.1162, -8.3161e-02, 2.023e-02, -6.9195e-03, 4.5914e-03, 4.9283e-02, 3.0344e-02, -3.5255e-02),
    10: (-5.1862, -1.624e-01, 1.8996e-02, -3.732e-02, 1.8092e-02, 3.2928e-02, -1.3365e-03, -1.6428e-02),
    11: (-5.3867, -5.2452e-02, -1.3251e-02, 1.2179e-02, 4.3355e-03, 1.5528e-03, 8.6576e-04, -5.5265e-04),
    12: (-13.917, -1.2166e-01, 2.0745e-02, 1.7169e-03, 2.2101e-05, -8.0293e-05, -2.3356e-05, 4.2476e-06),
    13: (-5.1884, -5.8632e-02, 1.5037e-02, -2.8577e-03, 2.4442e-04, 7.7236e-07, -1.6603e-06, 5.6608e-08),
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
