"""US8773771B2/example-2: miniature camera lens, 4 elements, 3 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3 / 2.5
HALF_FIELD = 37.56

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (2.235, 0.78, (1.53368, 55.9)),
    (-1.459, 0.05, None),
    (-3.359, 0.39, (1.58366, 30.31)),
    (2.059, 0.44, None),  # 5
    (-3.759, 0.73, (1.53368, 55.9)),
    (-0.621, 0.11, None),
    (-7.312, 0.4, (1.53368, 55.9)),
    (0.798, 0.68, None),
    (0.0, 0.3, (1.51633, 64.14)),  # 10
    (0.0, 0.28, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.57, -8.07021e-02, -3.78734e-02, -2.29717e-01, 1.00622e-01, -2.48014e-02, 0.0, 0.0),
    3: (-11.18, -3.61943e-01, 3.52348e-01, -2.20672e-01, -2.72644e-02, -3.43088e-02, 0.0, 0.0),
    4: (-64.296, -2.52382e-01, 1.58717e-01, 2.07503e-01, -1.53876e-01, 2.7869e-02, 0.0, 0.0),
    5: (-11.706, 5.64289e-02, -7.37461e-02, 3.8701e-02, 2.38988e-02, -1.21438e-02, 0.0, 0.0),
    6: (-3.551, -1.33343e-01, 3.45618e-01, -2.82505e-01, 6.91217e-02, 2.13277e-03, 1.67222e-03, -7.8008e-03),
    7: (-3.323, -2.96325e-01, 3.33203e-01, -1.07909e-01, 1.30004e-02, 6.14409e-04, 7.86108e-05, 2.21878e-04),
    9: (-7.525, -7.96931e-02, 2.18417e-02, -4.97927e-03, 4.07108e-04, -5.81818e-06, -7.35653e-07, -1.24411e-06),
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
