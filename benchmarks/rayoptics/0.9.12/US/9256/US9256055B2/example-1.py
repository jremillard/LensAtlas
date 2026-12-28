"""US9256055B2/example-1: miniature camera lens, 7 elements, 4.54 mm, f/1.64. RayOptics 0.9.12.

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
EPD = 4.54 / 1.64
HALF_FIELD = 32.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.902, 0.415, (1.5346, 56.16)),  # 1
    (2.154, 0.372, None),
    (0.0, -0.31, None),  # 3: stop
    (2.804, 0.835, (1.5346, 56.16)),
    (-4.629, 0.025, None),  # 5
    (2.635, 0.281, (1.6355, 23.911)),
    (1.229, 0.215, None),
    (10.737, 0.39, (1.5346, 56.16)),
    (-6.667, 0.504, None),
    (-2.053, 0.475, (1.6355, 23.911)),  # 10
    (-2.334, 0.033, None),
    (2.335, 0.392, (1.5438, 55.57)),
    (5.444, 0.504, None),
    (-4.682, 0.3, (1.5438, 55.57)),
    (4.277, 0.06, None),  # 15
    (0.0, 0.3, (1.5168, 64.198)),
    (0.0, 0.711, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, -2.585e-02, -1.346e-02, 3.021e-03, -7.914e-03, 3.743e-03, -5.404e-04, -8.605e-06),
    2: (0.0, -3.053e-02, -1.724e-02, -1.056e-03, 3.264e-04, 2.72e-04, 7.458e-05, -5.306e-05),
    4: (0.0, 1.738e-02, -2.979e-03, 6.816e-03, -2.504e-04, -3.703e-04, 4.421e-05, 2.125e-05),
    5: (0.0, 8.35e-02, -3.576e-02, 3.944e-03, 5.485e-03, -2.325e-03, 1.804e-04, 7.832e-10),
    6: (-22.44, -7.495e-02, 4.811e-03, 7.677e-03, -4.413e-04, -5.191e-04, -5.45e-09, -2.786e-10),
    7: (-5.106, 2.786e-03, -2.679e-02, 2.158e-02, 2.014e-03, -8.549e-03, 4.813e-03, -3.777e-12),
    8: (0.0, 1.333e-01, -2.718e-02, -2.275e-02, 4.214e-03, 7.364e-03, -3.03e-03, 0.0),
    9: (0.0, 1.166e-01, 8.934e-03, -2.356e-02, 6.432e-03, 8.451e-05, -3.635e-04, 0.0),
    10: (0.0, 1.826e-01, -1.172e-01, 4.533e-02, -5.34e-03, -1.253e-03, 2.332e-10, 9.965e-12),
    11: (-1.36, 2.895e-02, -1.823e-02, 1.721e-04, 3.419e-03, -3.69e-04, 1.495e-05, -7.93e-05),
    12: (-10.57, -6.43e-03, -3.412e-02, 6.072e-03, 2.003e-04, -3.274e-05, -5.291e-06, 1.691e-06),
    13: (0.0, 1.46e-02, -4.644e-02, 1.435e-02, -2.257e-03, 1.691e-04, 1.634e-06, 5.86e-07),
    14: (2.518, -4.876e-02, 1.146e-02, 7.163e-04, -7.095e-05, -2.653e-05, 2.233e-07, 4.051e-07),
    15: (-33.54, -4.782e-02, 8.143e-03, -6.599e-04, 2.774e-05, -1.581e-06, -9.307e-07, 1.71e-07),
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
