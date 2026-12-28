"""US11994747B2/example-4: miniature camera lens, 9 elements, 5.75 mm, f/2. RayOptics 0.9.12.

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
EPD = 5.75 / 2
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.345, 0.828, (1.5443, 55.9)),  # 1: stop
    (22.067, 0.033, None),
    (5.012, 0.243, (1.6707, 19.2)),
    (3.333, 0.327, None),
    (-23.963, 0.314, (1.6707, 19.2)),  # 5
    (-81.689, 0.204, None),
    (25.476, 0.445, (1.5443, 55.9)),
    (-28.223, 0.059, None),
    (-156.156, 0.318, (1.5443, 55.9)),
    (-34.855, 0.241, None),  # 10
    (-10.808, 0.655, (1.5443, 55.9)),
    (-13.771, 0.166, None),
    (-3.25, 0.266, (1.6707, 19.2)),
    (-2.44, 0.187, None),
    (7.71, 0.549, (1.5443, 55.9)),  # 15
    (6.586, 0.689, None),
    (52.942, 0.462, (1.5443, 55.9)),
    (2.479, 0.25, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.462, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.2838, 1.283e-03, 5.884e-04, -2.405e-03, 2.152e-03, -1.315e-03, 3.87e-04, -5.54e-05),
    2: (0.0, -4.213e-02, 5.698e-02, -5.942e-02, 4.369e-02, -2.071e-02, 5.445e-03, -6.032e-04),
    3: (-6.917, -3.939e-02, 2.678e-02, -1.436e-02, 8.812e-03, -4.467e-03, 1.351e-03, -1.512e-04),
    4: (-9.354, 1.99e-02, -3.649e-02, 3.764e-02, -3.134e-02, 1.678e-02, -4.859e-03, 6.295e-04),
    5: (0.0, 1.656e-02, -7.68e-03, -3.707e-03, 2.869e-03, 5.435e-03, -3.992e-03, 6.593e-04),
    6: (0.0, 1.359e-02, -2.215e-03, 4.719e-03, -6.638e-03, 1.213e-02, -4.794e-03, 2.621e-04),
    7: (0.0, -4.597e-02, 3.066e-02, -5.076e-02, 3.734e-02, -1.655e-02, 6.497e-03, -1.492e-03),
    8: (0.0, -2.187e-02, -2.208e-02, -1.721e-02, 1.256e-02, 1.546e-04, -1.47e-03, 9.673e-05),
    9: (0.0, 3.834e-02, -7.834e-02, 2.357e-02, -1.238e-03, 3.675e-04, -5.793e-04, -6.211e-05),
    10: (0.0, 1.849e-02, -4.768e-02, 8.352e-03, 1.024e-03, 1.664e-04, -5.894e-04, 1.562e-04),
    11: (0.0, -3.604e-02, 4.063e-03, -1.369e-02, 1.967e-04, 1.365e-03, 3.866e-04, -1.393e-04),
    12: (0.0, -8.85e-02, 4.272e-02, -1.185e-02, -6.052e-04, 1.413e-03, -3.496e-04, 2.876e-05),
    13: (0.1618, -5.698e-02, 3.379e-02, -9.8e-03, 2.774e-03, -5.119e-04, 4.89e-05, -2.28e-06),
    14: (-3.419, -1.471e-02, 2.609e-03, -2.289e-03, 1.788e-03, -3.565e-04, 1.896e-05, 3.153e-07),
    15: (0.0, 2.321e-03, -1.315e-02, 3.64e-03, -7.456e-04, 5.809e-05, 5.223e-06, -7.367e-07),
    16: (0.0, 5.579e-03, -4.187e-03, 2.42e-04, 7.809e-05, -1.497e-05, 9.969e-07, -2.387e-08),
    17: (0.0, -6.55e-02, 1.742e-02, -1.968e-03, 8.482e-05, 1.574e-06, -2.448e-07, 5.601e-09),
    18: (-8.167, -3.928e-02, 9.918e-03, -1.857e-03, 2.171e-04, -1.523e-05, 5.9e-07, -9.628e-09),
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
