"""US11391920B2/embodiment-1: miniature camera lens, 6 elements, 3.5 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.5 / 1.8
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (2.49, 0.29, (1.5445, 55.99)),
    (3.533, 0.099, None),
    (-173.249, 0.22, (1.6614, 20.41)),
    (8.953, 0.06, None),  # 5
    (1.537, 0.382, (1.5445, 55.99)),
    (2.438, 0.294, None),
    (3.047, 0.251, (1.6355, 23.97)),
    (1.96, 0.145, None),
    (9.986, 0.622, (1.5445, 55.99)),  # 10
    (-2.369, 0.994, None),
    (1.15, 0.473, (1.5352, 56.12)),
    (0.848, 0.555, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.406, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-4.4244, -2.7201e-02, 7.2388e-03, -1.6358e-02, 5.8563e-05, 0.0, 0.0, 0.0),
    3: (-40.481, -7.3757e-03, -2.4147e-01, 2.9621e-01, -1.1191e-01, 0.0, 0.0, 0.0),
    4: (-90.0, 5.2233e-02, -3.7467e-01, 6.062e-01, -3.9848e-01, 1.053e-01, 0.0, 0.0),
    5: (36.442, -4.2511e-02, -2.2416e-01, 5.0076e-01, -4.5711e-01, 1.6822e-01, 0.0, 0.0),
    6: (0.49507, -2.1304e-01, 3.8839e-02, -6.1935e-02, -3.0026e-02, 3.1353e-02, 0.0, 0.0),
    7: (0.77957, -7.6728e-02, 1.3622e-02, -1.2567e-01, 5.5696e-02, 0.0, 0.0, 0.0),
    8: (3.9377, -3.3504e-01, 1.8616e-01, -1.2952e-01, 6.3838e-02, -3.2722e-03, -5.9456e-03, 0.0),
    9: (-7.8911, -1.8667e-01, 1.4765e-01, -1.0921e-01, 3.5516e-03, 9.2564e-02, -6.5094e-02, 1.2629e-02),
    10: (-90.0, -5.132e-02, 8.8292e-02, -1.2119e-01, 6.4765e-02, 6.3679e-04, -6.9669e-03, 0.0),
    11: (-1.8241, -1.0338e-01, 1.181e-01, -1.182e-01, 1.0259e-01, -6.1509e-02, 2.2653e-02, -3.4703e-03),
    12: (-0.98377, -3.046e-01, 1.0692e-01, -3.4201e-02, 8.7674e-03, -1.5219e-03, 1.6096e-04, -7.814e-06),
    13: (-2.1556, -1.5648e-01, 7.2198e-02, -2.2957e-02, 4.6752e-03, -5.8306e-04, 4.0433e-05, -1.1865e-06),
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
