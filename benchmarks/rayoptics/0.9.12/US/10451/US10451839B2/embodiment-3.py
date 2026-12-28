"""US10451839B2/embodiment-3: miniature camera lens, 6 elements, 4.341 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.341 / 2.2
HALF_FIELD = 41.635

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.88, 0.688, (1.5439, 55.95)),
    (5.254, 0.078, None),
    (5.549, 0.273, (2.1019, 16.79)),
    (3.644, 0.306, None),  # 5
    (-78.618, 0.555, (1.5439, 55.95)),
    (-4.75, 0.258, None),
    (-5.472, 0.187, (1.7174, 29.52)),
    (-5.87, 0.399, None),
    (2.84, 0.45, (1.5352, 56.12)),  # 10
    (-32.497, 0.825, None),
    (-1.328, 0.2, (1.5352, 56.12)),
    (-9.146, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.421, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17511, 1.3248e-02, -9.8044e-03, -2.4849e-04, 1.32e-02, -7.7038e-03, 4.4483e-03, -2.0458e-03),
    3: (19.371, -1.4227e-01, 1.265e-01, -2.9023e-02, -2.9353e-02, 1.6368e-02, 1.4226e-02, 1.1418e-03),
    4: (22.462, -1.4462e-01, 1.5557e-01, -6.0086e-02, -2.0341e-02, 1.2632e-02, 1.2558e-02, -5.4695e-03),
    5: (4.548, -6.7149e-02, 9.5063e-02, -2.5506e-02, 1.0054e-02, -4.2616e-02, 3.885e-02, -8.6762e-03),
    6: (0.0, -6.9224e-02, 4.403e-04, -6.8589e-05, -1.3525e-02, 2.3903e-02, -2.4674e-02, 1.4212e-02),
    7: (1.6539, -7.2247e-02, -1.5486e-02, 2.032e-03, 2.0733e-03, -1.2995e-02, 9.8902e-03, -2.284e-03),
    8: (-55.092, -1.2364e-01, 7.0597e-02, -1.4071e-02, -1.0321e-04, 2.5042e-03, -1.2722e-03, 1.7113e-04),
    9: (-1.4538, -1.2278e-01, 6.0533e-02, -9.4453e-04, -2.154e-03, -3.37e-04, 1.1709e-04, 4.163e-06),
    10: (-1.1449, -6.0821e-02, -7.9765e-04, -4.7511e-04, -9.2076e-04, 5.9007e-04, -1.9339e-04, 2.1327e-05),
    11: (-2586.1, 3.3329e-02, -3.191e-02, 9.0212e-03, -1.5413e-03, 1.7983e-04, -1.578e-05, 7.7209e-07),
    12: (-1.6399, 2.1543e-02, -1.5729e-02, 5.8188e-03, -9.8932e-04, 8.9973e-05, -4.168e-06, 9.3697e-08),
    13: (-281.25, 5.805e-03, -8.3591e-03, 2.6449e-03, -5.1176e-04, 5.2753e-05, -2.6571e-06, 5.8409e-08),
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
