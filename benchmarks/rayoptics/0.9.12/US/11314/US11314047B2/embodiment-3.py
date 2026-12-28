"""US11314047B2/embodiment-3: miniature camera lens, 6 elements, 5.374 mm, f/1.75. RayOptics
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
EPD = 5.374 / 1.75
HALF_FIELD = 36.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.49, None),  # 1: stop
    (2.596, 0.687, (1.5444, 55.82)),
    (7.774, 0.621, None),
    (15.048, 0.267, (1.6701, 19.39)),
    (12.96, 0.223, None),  # 5
    (29.322, 0.548, (1.5444, 55.82)),
    (-11.448, 0.463, None),
    (-3.109, 0.751, (1.6449, 22.54)),
    (-14.122, 0.086, None),
    (7.498, 1.303, (1.5444, 55.82)),  # 10
    (-2.06, 0.634, None),
    (-11.71, 0.648, (1.5444, 55.82)),
    (2.08, 0.647, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.313, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.20418, 1.7067e-05, 1.0697e-05, 6.7059e-06, -2.5132e-07, -5.3863e-07, -6.0982e-07, -2.3054e-07, -9.0357e-08, -2.956e-08),
    3: (0.1207, 3.8666e-07, -1.2284e-05, -1.8239e-05, -7.2435e-06, -2.1177e-06, -8.7462e-07, -3.746e-07, -1.2861e-07, -2.2194e-08),
    4: (98.09, -1.4795e-02, 5.0643e-03, -7.6242e-04, -3.6156e-04, 3.38e-04, -1.5724e-04, 5.0206e-05, -8.7763e-06, -4.0584e-07),
    5: (82.48, -1.7444e-02, 6.0472e-03, 2.3275e-03, -6.6616e-03, 6.5042e-03, -3.8898e-03, 1.4252e-03, -2.9194e-04, 2.0796e-05),
    6: (431.39, -2.5923e-02, -2.7114e-03, 1.6203e-02, -6.3216e-02, 1.0382e-01, -9.8477e-02, 5.4557e-02, -1.6473e-02, 2.0927e-03),
    7: (-256.17, -4.4791e-02, 8.2111e-04, 2.5223e-02, -6.8487e-02, 8.1853e-02, -5.7561e-02, 2.433e-02, -5.7043e-03, 5.6804e-04),
    8: (-13.745, -7.0174e-02, 2.2249e-02, -1.6395e-02, 1.5921e-02, -1.4522e-02, 8.4487e-03, -2.6751e-03, 4.2397e-04, -2.6556e-05),
    9: (-33.22, -2.5504e-02, 3.1274e-03, -6.6704e-04, 4.2287e-04, -2.5239e-04, 8.7643e-05, -1.5587e-05, 1.3336e-06, -4.3173e-08),
    10: (-213.35, 1.6642e-02, -1.6869e-02, 5.4314e-03, 2.4437e-04, -9.1035e-04, 3.5463e-04, -6.8742e-05, 6.8132e-06, -2.6977e-07),
    11: (-1.9572, 2.4505e-02, -8.6325e-03, 8.657e-04, 6.5847e-04, -2.6074e-04, 4.1056e-05, -3.2782e-06, 1.2954e-07, -1.9673e-09),
    12: (7.9879, -2.3387e-02, 7.8716e-04, 1.1249e-03, -2.3338e-04, 2.2983e-05, -1.3228e-06, 4.5376e-08, -8.7306e-10, 6.7913e-12),
    13: (-6.4952, -1.7819e-02, 3.5524e-03, -5.2147e-04, 5.3528e-05, -3.6496e-06, 1.5284e-07, -3.5183e-09, 3.3197e-11, -9.7747e-14),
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
