"""US10871632B2/embodiment-2: miniature camera lens, 6 elements, 3.95 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.95 / 2
HALF_FIELD = 41.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.104, None),  # 1: stop
    (2.729, 0.186, (2.1386, 70)),
    (3.54, 0.084, None),
    (3.366, 0.63, (1.5097, 67.79)),
    (28.362, 0.095, None),  # 5
    (4.998, 0.212, (1.6653, 27.2)),
    (2.647, 0.229, None),
    (6.356, 0.425, (1.51, 70)),
    (-51.71, 0.52, None),
    (-3.767, 0.45, (1.611, 58.37)),  # 10
    (-6.19, 0.092, None),
    (1.671, 0.812, (2.0996, 60.58)),
    (1.319692, 0.572, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.569, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.90476, -2.7612805e-02, -1.282891e-02, -1.6332864e-02, 2.6432192e-02, -8.03384e-04, -7.231032e-03, -1.1273146e-02),
    3: (3.2263, -2.3929323e-02, -6.6913479e-02, 4.3217368e-02, 1.5972794e-02, -2.3951848e-02, -3.0468755e-02, 9.116564e-03),
    4: (6.86, 2.2933404e-02, -4.4655606e-02, -4.1275136e-02, 1.9854671e-02, -9.648719e-03, 1.3192398e-02, -5.7289148e-02),
    5: (-3719.3, -5.7832977e-02, 2.6246777e-02, -1.3667285e-01, 5.5068776e-02, 7.489449e-03, -1.3073321e-02, 1.671462e-03),
    6: (-5.4684, -1.4774536e-01, 2.7852049e-02, -2.5419012e-02, -3.2388017e-02, 8.408051e-02, -3.3653094e-02, 9.6259e-04),
    7: (-13.706, -2.0395863e-02, 4.0115008e-02, -1.3425293e-01, 2.0157733e-01, -1.2303429e-01, 3.3562017e-02, -4.157199e-03),
    8: (-37.08, 6.375336e-03, -1.7525199e-02, 6.3453065e-02, -5.6639258e-02, -2.749758e-03, 2.539528e-02, -8.752209e-03),
    9: (626.49, -2.3904507e-02, -8.2021996e-02, 1.2546738e-01, -9.6369117e-02, 4.2812234e-02, -6.529467e-03, -3.05056e-04),
    10: (-75.097, 1.6912598e-01, -3.0710886e-01, 3.8894152e-01, -4.355491e-01, 3.0552587e-01, -1.1650138e-01, 1.772429e-02),
    11: (4.1029, -9.7463755e-02, 2.0958584e-01, -2.6271192e-01, 1.7421767e-01, -6.5279208e-02, 1.27e-02, -9.75e-04),
    12: (-12.702, -1.3628917e-01, 3.084601e-02, -3.205959e-03, 4.14496e-05, 4.15e-05, 1.48e-06, -9.66e-07),
    13: (-9.9883, -6.43e-02, 1.5980458e-02, -2.678893e-03, 1.833e-04, 2.86e-06, -6.24e-07, 9.52e-10),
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
