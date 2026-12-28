"""US11340435B2/embodiment-3: miniature camera lens, 6 elements, 3.332 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.332 / 1.8
HALF_FIELD = 42.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.229, None),  # 1: stop
    (2.05, 0.353, (1.5445, 55.99)),
    (3.134, 0.085, None),
    (2.068, 0.363, (1.6614, 20.41)),
    (1.912, 0.231, None),  # 5
    (5.258, 0.508, (1.5445, 55.99)),
    (-15.646, 0.221, None),
    (5.879, 0.25, (1.6355, 23.97)),
    (2.63, 0.142, None),
    (13.173, 1.145, (1.5445, 55.99)),  # 10
    (-0.977, 0.182, None),
    (8.215, 0.48, (1.5352, 56.12)),
    (0.846, 0.555, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.274, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.80355, -1.1896e-02, 2.276e-02, 1.6055e-02, -3.8478e-02, 3.6189e-02, 0.0, 0.0),
    3: (-16.637, -1.9459e-01, 4.0809e-01, -4.6095e-01, 3.3905e-01, -1.0792e-01, 0.0, 0.0),
    4: (0.78072, -3.33e-01, 3.1726e-01, -1.9766e-01, -7.603e-02, 2.2821e-01, -1.3931e-01, 0.0),
    5: (-0.81584, -1.1809e-01, -4.7495e-03, 2.4035e-01, -4.3359e-01, 3.3952e-01, -1.1778e-01, 0.0),
    6: (18.472, -2.9254e-02, -3.6039e-02, -4.7478e-02, 8.0904e-02, -7.9782e-02, 0.0, 0.0),
    7: (-90.0, -2.1789e-02, -2.0765e-01, 5.2594e-01, -1.0219e+00, 1.0818e+00, -6.1122e-01, 1.4402e-01),
    8: (17.296, -2.1262e-01, -9.3293e-02, 3.4482e-01, -5.6858e-01, 4.147e-01, -1.0414e-01, 0.0),
    9: (-17.118, -1.1263e-01, 2.4965e-02, 2.521e-02, -6.5219e-02, 5.1301e-02, -1.5584e-02, 1.5222e-03),
    10: (-90.0, -3.212e-02, 4.315e-02, -4.109e-02, 2.2919e-02, -6.789e-03, 7.9115e-04, 0.0),
    11: (-4.9673, -1.9915e-01, 2.4351e-01, -2.297e-01, 1.4099e-01, -4.6875e-02, 7.8005e-03, -5.1409e-04),
    12: (-59.739, -1.6022e-01, 6.8161e-02, -2.3279e-02, 7.4708e-03, -1.5352e-03, 1.6368e-04, -6.9621e-06),
    13: (-4.4422, -8.0604e-02, 3.6688e-02, -1.1652e-02, 2.3833e-03, -3.0312e-04, 2.1597e-05, -6.5111e-07),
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
