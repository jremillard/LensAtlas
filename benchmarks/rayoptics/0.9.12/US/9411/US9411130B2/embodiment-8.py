"""US9411130B2/embodiment-8: miniature camera lens, 6 elements, 7.5 mm, f/1.88. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 7.5 / 1.88
HALF_FIELD = 33.29

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.211, 1.28, (1.53113, 55.75)),  # 1
    (16.055, 0.1, None),
    (0.0, 0.208, None),  # 3: stop
    (4.178, 0.58, (1.65055, 21.53)),
    (2.921, 0.847, None),  # 5
    (-36.471, 1.18, (1.53113, 55.75)),
    (-7.156, 0.175, None),
    (-5.858, 0.7, (1.65055, 21.53)),
    (-6.0, 0.332, None),
    (-25.55, 1.17, (1.53113, 55.75)),  # 10
    (-1.815, 0.244, None),
    (-4.805, 0.58, (1.53113, 55.75)),
    (2.077, 0.605, None),
    (0.0, 0.8, (1.5168, 64.2)),
    (0.0, 0.7, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (0.0, 6.242e-04, 2.2e-04, -2.353e-06, 6.726e-06, 0.0),
    2: (0.0, -1.129e-02, 4.4e-03, -7.993e-04, 5.335e-05, 0.0),
    4: (0.0, -2.906e-02, 5.711e-03, -8.446e-04, 7.171e-06, 0.0),
    5: (0.0, -2.2e-02, 4.47e-03, -5.047e-04, 3.96e-05, 0.0),
    6: (0.0, -9.394e-03, 9.49e-04, -3.007e-04, 7.23e-05, 0.0),
    7: (0.0, -3.739e-02, 5.268e-03, -3.138e-04, 2.061e-05, 0.0),
    8: (0.0, -2.974e-02, 1.621e-03, 7.105e-04, -5.013e-05, 0.0),
    9: (0.0, -1.046e-02, -3.443e-04, 1.029e-04, 1.493e-05, 0.0),
    10: (0.0, -1.819e-02, 1.263e-03, -7.883e-05, 4.589e-06, 0.0),
    11: (-5.283, -1.662e-02, 3.31e-03, -2.003e-04, 3.01e-06, 0.0),
    12: (-1.705, -8.573e-03, 1.991e-03, -1.183e-04, 2.26e-06, 0.0),
    13: (-9.59, -9.915e-03, 9.747e-04, -7.707e-05, 3.139e-06, -5.35e-08),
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
