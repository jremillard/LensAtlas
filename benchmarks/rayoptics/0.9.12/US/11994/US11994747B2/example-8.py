"""US11994747B2/example-8: miniature camera lens, 9 elements, 5.89 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.89 / 2
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.486, 0.697, (1.5443, 55.9)),  # 1: stop
    (20.152, 0.09, None),
    (4.082, 0.243, (1.6707, 19.2)),
    (2.859, 0.324, None),
    (79.149, 0.25, (1.6707, 19.2)),  # 5
    (36.013, 0.309, None),
    (34.0, 0.471, (1.5443, 55.9)),
    (-119.441, 0.047, None),
    (-23.489, 0.319, (1.5443, 55.9)),
    (-42.072, 0.27, None),  # 10
    (12.758, 0.501, (1.5443, 55.9)),
    (-13.176, 0.305, None),
    (-3.202, 0.315, (1.6707, 19.2)),
    (-2.737, 0.03, None),
    (6.229, 0.35, (1.5443, 55.9)),  # 15
    (5.419, 0.663, None),
    (294.539, 0.772, (1.5443, 55.9)),
    (2.612, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.622, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.1517, 9.8e-05, -4.459e-03, 1.811e-03, -8.218e-04, -1.503e-04, 1.221e-04, -3.482e-05),
    2: (0.0, -2.324e-02, 2.571e-02, -1.678e-02, 5.364e-03, -5.919e-04, -1.647e-04, 2.823e-05),
    3: (-21.24, -2.734e-02, 3.11e-02, -1.066e-02, 4.557e-03, -1.297e-03, 1.414e-04, -2.919e-06),
    4: (-12.53, 1e-02, -5.599e-03, 1.773e-02, -2.924e-03, 7.515e-04, -1.118e-03, 3.424e-04),
    5: (0.0, 1.942e-02, 2.708e-03, 7.012e-03, 4.241e-03, -2.792e-03, -1.07e-03, 4.916e-04),
    6: (0.0, 3.103e-02, 1.795e-03, 7.714e-03, 3.084e-03, -2.004e-03, -1.362e-03, 5.002e-04),
    7: (0.0, -1.691e-02, -5.889e-03, 2.098e-03, -1.02e-04, 7.933e-04, -1.08e-04, -7.442e-05),
    8: (0.0, -1.588e-02, -1.101e-02, -1.157e-03, 8.931e-04, -1.358e-04, -3.902e-05, -3.046e-05),
    9: (0.0, -2.072e-02, -4.226e-03, 2.11e-03, 8.804e-05, 1.663e-04, -1.877e-05, -5.095e-05),
    10: (0.0, -5.517e-02, -1.05e-03, 2.105e-03, 8.162e-04, 1.682e-04, -3.481e-05, -2.726e-05),
    11: (0.0, -4.976e-02, -2.745e-03, -4.044e-03, 3.231e-04, 5.257e-04, 4.486e-05, -4.194e-05),
    12: (0.0, -5.632e-02, 1.1e-02, -2.063e-03, -1.256e-03, 1.117e-03, -2.668e-04, 1.954e-05),
    13: (1.273, -4.936e-02, 2.725e-02, -1.15e-02, 4.137e-03, -6.79e-04, 3.164e-05, 2.081e-06),
    14: (-6.318, -3.865e-02, 1.268e-02, -7.562e-03, 2.476e-03, -3.165e-04, 1.487e-05, -4.455e-07),
    15: (0.0, -9.864e-03, -7.718e-03, 5.913e-04, 2.531e-04, -7.652e-05, 7.714e-06, -2.488e-07),
    16: (0.0, -2.321e-02, 1.943e-03, -7.057e-04, 1.115e-04, -7.753e-06, -2.288e-08, 2.538e-08),
    17: (0.0, -7.594e-02, 1.601e-02, -1.767e-03, 1.431e-04, -8.638e-06, 3.137e-07, -4.652e-09),
    18: (-8.119, -4.207e-02, 1.121e-02, -2.07e-03, 2.381e-04, -1.598e-05, 5.752e-07, -8.57e-09),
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
