"""US9494773B2/embodiment-5: miniature camera lens, 5 elements, 3.809 mm, f/2.52. RayOptics 0.9.12.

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
EPD = 3.809 / 2.52
HALF_FIELD = 35.83

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.145, None),  # 1: stop
    (1.76, 0.788, (1.5251, 56.27)),
    (-11.342, 0.025, None),
    (5.761, 0.3, (1.6319, 23.42)),
    (2.232, 0.374, None),  # 5
    (-10.505, 0.533, (1.5251, 56.27)),
    (-2.504, 0.106, None),
    (-1.473, 0.383, (1.5251, 56.27)),
    (-1.664, 0.282, None),
    (2.861, 0.892, (1.5251, 56.27)),  # 10
    (1.341, 0.3, None),
    (0.0, 0.3, (1.5168, 64.2)),
    (0.0, 0.516, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.917, 2.696e-02, 2.79e-02, -4.667e-02, -4.163e-02, 6.953e-02, 0.0, 0.0),
    3: (89.85, 7.364e-02, -2.672e-01, 2.408e-01, -8.438e-02, 2.854e-02, 0.0, 0.0),
    4: (0.0, 1.87e-02, -5.45e-02, -1.626e-01, 2.888e-01, -8.292e-02, 0.0, 0.0),
    5: (1.271, -6.518e-02, 2.086e-01, -3.682e-01, 3.351e-01, -9.85e-02, 0.0, 0.0),
    6: (76.82, -1.238e-01, -1.338e-02, 1.788e-01, -7.091e-02, -3.139e-02, 3.007e-02, 0.0),
    7: (0.0, -5.451e-02, -6.699e-02, 1.128e-01, -3.368e-02, 2.421e-03, 1.885e-03, 0.0),
    8: (-5.419, 8.161e-02, -2.447e-02, -7.46e-02, 7.67e-02, -2.239e-02, -9.529e-04, 0.0),
    9: (-6.814, -5.883e-02, 1.519e-01, -1.655e-01, 8.726e-02, -1.865e-02, 7.439e-04, 0.0),
    10: (0.0, -2.531e-01, 6.637e-02, -4.082e-03, 1.532e-04, -5.775e-05, -1.313e-05, 0.0),
    11: (-2.845, -1.395e-01, 6.53e-02, -2.218e-02, 4.781e-03, -5.903e-04, 3.336e-05, -3.589e-07),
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
