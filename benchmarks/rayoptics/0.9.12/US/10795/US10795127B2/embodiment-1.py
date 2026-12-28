"""US10795127B2/embodiment-1: miniature camera lens, 6 elements, 4.282 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.282 / 2
HALF_FIELD = 39.36

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.235, None),  # 1: stop
    (2.107, 0.393, (1.5988, 38)),
    (4.253, 0.039, None),
    (4.5, 0.62, (1.5534, 55.9)),
    (14.595, 0.033, None),  # 5
    (4.898, 0.247, (1.7083, 23.5)),
    (2.543, 0.221, None),
    (7.278, 0.508, (1.71, 55.8)),
    (-28.826, 0.435, None),
    (-3.988, 0.379, (1.6417, 21.4)),  # 10
    (-8.582, 0.259, None),
    (1.693, 1.01, (1.5431, 55.7)),
    (1.448, 0.504, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.497, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.18948, -1.0452711e-02, -4.139775e-03, -1.6864371e-02, 1.3809348e-02, -8.451463e-03, 5.369733e-03, -1.477426e-03),
    3: (9.021, -1.5600484e-02, -4.8290487e-02, 3.3457095e-02, 3.928235e-03, -1.2530537e-02, 4.917379e-03, -1.503653e-03),
    4: (3.0592, 2.0529757e-02, -3.1191894e-02, 1.1506623e-02, 4.1660785e-02, -2.7647099e-02, -1.906206e-03, 9.38531e-04),
    5: (-616.32, -3.2970299e-02, 1.4615214e-02, -1.3583345e-01, 7.0488488e-02, 1.5314832e-02, -1.3355326e-02, 9.29013e-04),
    6: (-2.1839, -1.2952649e-01, -1.133739e-03, -3.9387831e-02, -3.3678722e-02, 8.7018539e-02, -3.1276113e-02, 1.717185e-03),
    7: (-9.488, -2.7876649e-02, 3.514033e-02, -1.2746196e-01, 1.987427e-01, -1.2964667e-01, 3.1934099e-02, 2.75883e-04),
    8: (-112.93, -2.442618e-03, -1.5534821e-02, 6.6590672e-02, -5.639501e-02, -2.024368e-03, 2.5058277e-02, -9.38845e-03),
    9: (-1294.5, -2.726803e-03, -7.6634796e-02, 1.2542749e-01, -9.7072478e-02, 4.2292054e-02, -6.646668e-03, -2.34832e-04),
    10: (-57.156, 1.428158e-01, -2.9134016e-01, 3.9322118e-01, -4.3874517e-01, 3.0509686e-01, -1.1591036e-01, 1.802542e-02),
    11: (-809.5, -8.4869473e-02, 2.0086002e-01, -2.624922e-01, 1.7474201e-01, -6.5125265e-02, 1.27e-02, -9.97e-04),
    12: (-6.8328, -8.4869473e-02, 2.8126036e-02, -3.567255e-03, 4.28012e-05, 5.15e-05, 3.44e-06, -1.21e-06),
    13: (-3.722, -1.2649922e-01, 1.7291078e-02, -2.705035e-03, 1.76784e-04, 2.51e-06, -6.46e-07, 1.65e-09),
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
