"""US10156705B1/embodiment-2: miniature camera lens, 6 elements, 4.61 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.61 / 2.2
HALF_FIELD = 40.065

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (1.666, 0.64, (1.5439, 55.95)),
    (22.819, 0.05, None),
    (5.74, 0.204, (1.6448, 22.44)),
    (2.505, 0.48, None),  # 5
    (110.891, 0.453, (1.5439, 55.95)),
    (-6.922, 0.066, None),
    (-3.427, 0.573, (1.6355, 23.97)),
    (-6.851, 0.35, None),
    (2.889, 0.313, (1.713, 53.87)),  # 10
    (7.694, 1.019, None),
    (-1.525, 0.35, (1.5352, 56.12)),
    (-8.056, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.14, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.28906, 2.038e-03, 1.1937e-02, -2.5775e-02, -1.9528e-03, 1.9262e-03, 1.1452e-02, -1.3775e-02),
    3: (232.32, -7.7511e-02, 1.0022e-01, -7.1425e-02, -3.4406e-02, 1.9866e-02, 1.1843e-02, -8.312e-03),
    4: (22.193, -1.1034e-01, 1.9052e-01, -9.4865e-02, -4.4491e-02, 1.9441e-02, 2.4907e-02, -1.036e-02),
    5: (4.2333, -6.2793e-02, 1.1939e-01, -5.2299e-02, -2.7428e-02, -8.5682e-03, 9.7476e-02, -7.0379e-02),
    6: (0.0, -7.1452e-02, -7.0859e-03, -2.4742e-02, -2.3265e-02, 5.3419e-02, 5.4912e-03, -1.2842e-02),
    7: (-67.504, -5.7828e-02, -1.7316e-02, 9.5155e-04, 1.1272e-02, -7.9788e-03, 8.4671e-03, -2.9243e-03),
    8: (-28.14, -7.7645e-02, 8.1057e-02, -1.6881e-02, -3.8783e-03, 1.3805e-03, -5.9326e-04, 2.7205e-05),
    9: (-15.725, -8.3036e-02, 5.6487e-02, -4.2166e-03, -2.3158e-03, -1.571e-04, 1.4986e-04, -7.2361e-06),
    10: (-0.20931, -5.0087e-02, -2.648e-03, -4.5649e-04, -1.1117e-03, 6.8539e-04, -1.5865e-04, 1.1411e-05),
    11: (0.0, 3.0699e-02, -3.4152e-02, 9.1321e-03, -1.508e-03, 1.576e-04, -1.0996e-05, 1.163e-07),
    12: (-1.2485, 2.5407e-02, -1.5231e-02, 5.8126e-03, -9.9346e-04, 8.9101e-05, -4.2404e-06, 9.1203e-08),
    13: (-16.063, 3.2485e-03, -9.2695e-03, 2.6643e-03, -5.0936e-04, 5.3418e-05, -2.674e-06, 6.199e-08),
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
