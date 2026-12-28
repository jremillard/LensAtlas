"""US11740435B2/example-5: miniature camera lens, 9 elements, 5.74 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.74 / 1.9
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.413, 0.511, (1.5443, 55.9)),  # 1: stop
    (2.392, 0.073, None),
    (2.529, 0.647, (1.5443, 55.9)),
    (62.755, 0.03, None),
    (6.905, 0.25, (1.6707, 19.2)),  # 5
    (3.334, 0.463, None),
    (15.786, 0.413, (1.5443, 55.9)),
    (12.047, 0.026, None),
    (8.53, 0.28, (1.5443, 55.9)),
    (178.61, 0.44, None),  # 10
    (-6.131, 0.269, (1.5443, 55.9)),
    (-7.013, 0.029, None),
    (79.83, 0.677, (1.5443, 55.9)),
    (-10.715, 0.138, None),
    (5.526, 0.51, (1.6707, 19.2)),  # 15
    (4.926, 0.417, None),
    (5.699, 0.86, (1.5443, 55.9)),
    (2.324, 0.35, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.574, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.8988, -7.729e-04, 5.368e-03, -8.221e-03, 6.934e-03, -3.496e-03, 8.518e-04, -8.515e-05),
    2: (-2.09, -2.829e-02, -9.306e-03, -1.01e-04, 1.41e-03, -4.909e-04, 6.015e-04, -1.732e-04),
    3: (0.1354, -4.229e-02, -1.405e-02, 1.741e-03, 2.068e-04, 1.691e-03, -3.345e-04, -2.892e-05),
    4: (0.0, 2.36e-03, -8.487e-03, 6.017e-04, 3.619e-03, -1.957e-03, 3.27e-04, 5.523e-05),
    5: (-13.53, 3.681e-04, 7.828e-03, -7.549e-03, 4.736e-03, -3.709e-03, 1.69e-03, -2.501e-04),
    6: (-2.563, -9.943e-04, 1.494e-02, -6.73e-03, -2.333e-04, 8.559e-04, 1.531e-04, -9.568e-05),
    7: (97.18, -1.7e-02, -1.662e-02, 8.868e-03, -3.254e-03, -1.576e-03, 1.3e-03, -2.969e-04),
    8: (0.0, -5.768e-02, -8.566e-03, -5.521e-04, -3.817e-05, 8.088e-04, -2.557e-04, -9.936e-06),
    9: (0.0, -7.18e-02, 2.453e-03, 1.601e-03, 1.739e-03, -5.335e-04, 8.842e-05, -8.434e-06),
    10: (0.0, -3.978e-02, -1.14e-02, 1.693e-02, -7.533e-03, 1.997e-03, -2.676e-04, 1.535e-05),
    11: (0.0, -4.411e-02, 3.984e-03, -2.442e-04, 1.74e-03, -5.124e-04, 4.619e-05, 6.44e-07),
    12: (0.0, -3.138e-02, -1.409e-02, 1.856e-02, -7.785e-03, 1.773e-03, -2.45e-04, 1.802e-05),
    13: (0.0, 1.268e-02, -1.889e-02, 7.431e-03, -2.314e-03, 4.679e-04, -6.541e-05, 1.971e-06),
    14: (0.0, 2.78e-02, -1.448e-02, 3.713e-04, 1.117e-03, -2.713e-04, 2.218e-05, -4.874e-07),
    15: (0.0, 1.549e-03, -2.174e-02, 8.001e-03, -1.87e-03, 2.841e-04, -2.345e-05, 6.762e-07),
    16: (-1.634, -1.006e-02, -1.215e-02, 4.417e-03, -8.364e-04, 9.185e-05, -5.315e-06, 1.151e-07),
    17: (-49.09, -4.833e-02, -3.564e-03, 3.664e-03, -6.138e-04, 4.624e-05, -1.625e-06, 2.058e-08),
    18: (-5.837, -3.33e-02, 5.644e-03, -6.459e-04, 5.035e-05, -2.467e-06, 6.532e-08, -6.706e-10),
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
