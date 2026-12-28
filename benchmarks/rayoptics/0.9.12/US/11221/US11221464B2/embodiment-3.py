"""US11221464B2/embodiment-3: miniature camera lens, 6 elements, 3.677 mm, f/2.3. RayOptics 0.9.12.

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
EPD = 3.677 / 2.3
HALF_FIELD = 41.715

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.035, None),  # 1: stop
    (2.273, 0.369, (1.5449, 55.93)),
    (2.455, 0.098, None),
    (1985.5, 0.209, (1.5449, 55.93)),
    (-3.247, 0.03, None),  # 5
    (2.051, 0.27, (1.6713, 19.24)),
    (1.65, 0.376, None),
    (3.834, 0.205, (1.651, 21.51)),
    (3.227, 0.145, None),
    (-7.279, 0.634, (1.5449, 55.93)),  # 10
    (-1.388, 0.755, None),
    (4.803, 0.425, (1.5449, 55.93)),
    (1.391, 0.976, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.22165, -5.1447e-02, -2.1615e-01, 4.643e-01, 2.5259e-02, -1.9665e+00, 2.8576e+00, -1.3435e+00),
    3: (-8.7442, -1.8716e-01, -2.0017e-01, -1.5895e-01, -1.105e-01, 2.5279e-01, 4.0722e-01, -2.0264e-01),
    4: (0.0, -1.609e-01, -1.4255e-01, 3.9233e-04, 3.9499e-03, -9.3e-02, 8.6496e-02, 3.9082e-01),
    5: (1.0892, 4.1788e-02, 1.4737e-02, 1.2127e-01, 1.1093e-01, -3.5459e-01, -4.1296e-01, 6.2714e-01),
    6: (-2.6875, -1.0421e-01, 8.1258e-02, -1.5486e-01, 1.6165e-02, 3.2065e-02, 3.9422e-02, -4.2776e-03),
    7: (-8.2124, -1.1318e-03, -3.408e-02, -2.2354e-02, 1.6175e-02, 7.6176e-04, 4.4282e-05, 6.0167e-03),
    8: (-0.269, -1.3831e-01, 8.312e-02, 2.2773e-02, -2.5388e-02, 2.041e-03, 1.1805e-04, -7.2717e-05),
    9: (-3.849, -8.7439e-02, 6.0518e-02, -1.2711e-02, 1.0459e-02, -4.1621e-03, -1.5204e-03, 4.1582e-04),
    10: (-91.833, 6.111e-02, -1.2928e-02, 2.7379e-02, -2.7408e-02, 1.1134e-02, -5.4495e-04, -5.2751e-04),
    11: (-4.1588, -5.935e-02, 3.9512e-02, 1.6989e-02, -7.2267e-03, 7.7334e-04, 1.7299e-05, -6.1334e-05),
    12: (-0.70499, -1.308e-01, 3.0205e-02, -4.7822e-03, 5.5503e-04, 2.6626e-06, -2.7661e-06, -1.3029e-07),
    13: (-4.3853, -7.2596e-02, 2.1977e-02, -4.637e-03, 5.0901e-04, -7.529e-06, -3.9055e-06, 2.732e-07),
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
