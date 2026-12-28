"""US10983310B2/embodiment-2: miniature camera lens, 6 elements, 3.607 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 3.607 / 2.2
HALF_FIELD = 39.26

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.85, 0.215, (1.671, 19.243)),
    (1.328, 0.037, None),
    (1.416, 0.521, (1.545, 55.987)),
    (6.963, 0.132, None),  # 5
    (1.95, 0.224, (1.64, 60.078)),
    (2.304, 0.356, None),
    (-4.457, 0.367, (1.535, 56.093)),
    (-2.296, 0.376, None),
    (-0.87, 0.276, (1.661, 20.373)),  # 10
    (-1.157, 0.035, None),
    (1.734, 1.036, (1.535, 56.093)),
    (1.382, 0.816, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.7498, -1.0995e-01, 5.7768e-02, -6.8458e-02, -2.4902e-02, 4.0694e-02, 1.1031e-01, -1.1692e-01),
    3: (-2.98, -1.4446e-01, 2.015e-01, -6.7804e-02, -3.3504e-01, 1.5972e-01, 5.9675e-01, -5.1318e-01),
    4: (0.9812, -2.4436e-01, 2.4632e-01, -2.4365e-01, -1.3958e-01, 1.5928e-01, 1.6552e-01, -2.3168e-01),
    5: (-350.0, -1.0707e-01, -4.8863e-03, 2.7637e-02, 2.4629e-02, -7.4138e-02, -1.098e-01, 1.6804e-01),
    6: (-3.8106, -1.904e-01, 1.6733e-02, -4.8104e-02, 2.2853e-02, 8.7259e-03, -8.6487e-02, 1.521e-01),
    7: (-0.63766, -8.8464e-02, -9.7415e-02, 4.5676e-02, 9.4213e-02, -7.5613e-02, -1.3688e-01, 1.3348e-01),
    8: (0.0, -1.5353e-01, 3.482e-02, -1.2697e-03, -5.6381e-03, 4.1203e-02, 4.562e-02, -1.083e-01),
    9: (2.8975, -1.2968e-01, 4.1744e-02, 3.3785e-02, -1.1009e-03, 1.0027e-02, 5.6387e-03, 3.2494e-03),
    10: (-4.7902, -8.587e-02, -8.0545e-03, -1.189e-02, 5.5107e-03, 6.4157e-04, -2.6413e-03, -5.9308e-04),
    11: (-3.9722, 9.9739e-04, -2.8617e-02, 2.301e-03, 2.7219e-03, 1.1078e-03, 4.1436e-04, -2.3348e-04),
    12: (-14.048, -1.0414e-01, 1.8228e-02, 1.7949e-04, -9.7318e-05, -1.3952e-05, -8.4879e-06, 2.0358e-06),
    13: (-6.1857, -4.3178e-02, 8.7975e-03, -1.4052e-03, 7.5803e-05, -5.6456e-07, 1.1521e-07, -2.8789e-08),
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
