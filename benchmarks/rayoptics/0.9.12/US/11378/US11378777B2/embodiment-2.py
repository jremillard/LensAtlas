"""US11378777B2/embodiment-2: miniature camera lens, 6 elements, 3.781 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.781 / 2.1
HALF_FIELD = 40.165

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (4.72, 0.277, (1.5449, 55.93)),
    (7.9, 0.03, None),
    (1.826, 0.21, (1.6713, 19.24)),
    (1.718, 0.144, None),  # 5
    (2.525, 0.25, (1.6713, 19.24)),
    (1.851, 0.13, None),
    (3.392, 0.509, (1.5439, 55.95)),
    (-5.853, 1.063, None),
    (-11.366, 0.57, (1.5449, 55.93)),  # 10
    (-1.121, 0.281, None),
    (-12.817, 0.418, (1.5449, 55.93)),
    (1.164, 1.087, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 4.8176e-02, 1.1336e-01, -2.1616e-01, -6.3219e-01, 2.8096e+00, -3.4664e+00, 1.4561e+00),
    3: (0.0, 2.371e-02, -6.1064e-02, -2.3523e-01, 1.7296e+00, -3.4396e+00, 3.0863e+00, -1.0747e+00),
    4: (-0.15732, -1.409e-01, -1.0574e-01, 1.2132e-01, -6.3311e-02, -1.0786e-01, 1.632e-01, -1.3112e-01),
    5: (-0.025615, -1.2466e-01, -2.918e-02, -3.2167e-02, 1.6853e-02, -7.5597e-03, -1.6826e-02, 3.6418e-03),
    6: (-19.735, -2.6807e-02, 2.148e-04, 1.6336e-02, 1.7036e-03, -4.5636e-03, -2.6381e-03, -2.6841e-03),
    7: (-6.5791, -7.0638e-02, 1.8973e-02, 4.394e-03, 1.4338e-03, 4.6855e-04, -9.012e-04, -2.3333e-03),
    8: (0.0, -2.4424e-02, -5.7717e-03, -1.8462e-03, 5.3489e-03, 3.5746e-03, -1.1063e-03, -4.8688e-04),
    9: (0.0, -1.2223e-02, -3.0719e-03, -4.9014e-03, 4.6555e-03, 5.2458e-04, 1.2382e-03, 2.3139e-04),
    10: (0.0, -3.2948e-02, 7.9344e-03, 1.7732e-03, -9.3432e-04, -5.0017e-04, -1.2982e-05, 5.7721e-05),
    11: (-4.1725, -4.0596e-02, 2.0591e-02, 1.262e-03, -5.7357e-04, -1.754e-04, -1.2702e-05, 1.321e-05),
    12: (0.0, -9.487e-03, -1.5414e-03, 1.1897e-03, -2.3764e-05, -1.7204e-05, -1.9893e-06, 3.801e-07),
    13: (-6.2216, -2.4251e-02, 3.7056e-03, -3.3869e-04, 1.0122e-06, 2.376e-06, -4.7271e-08, -1.0718e-08),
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
