"""US10712536B2/embodiment-3: miniature camera lens, 6 elements, 4.182 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.182 / 2.2
HALF_FIELD = 42.81

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (2.01, 0.463, (1.5352, 56.09)),
    (27.924, 0.02, None),
    (5.173, 0.24, (1.8081, 22.76)),
    (3.535, 0.323, None),  # 5
    (-4.536, 0.248, (1.9591, 17.47)),
    (-9.966, 0.116, None),
    (6.907, 0.519, (1.5352, 56.09)),
    (-17.47, 0.674, None),
    (20.481, 0.662, (1.5352, 56.09)),  # 10
    (-2.085, 0.895, None),
    (-1.477, 0.182, (1.5352, 56.09)),
    (6.691, 0.152, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.15558, 9.2419e-03, 1.1336e-02, -1.5192e-02, 1.4435e-02, -4.4592e-03, -3.4201e-04, 2.4706e-03),
    3: (171.99, 8.8904e-03, -9.7258e-03, 2.0774e-02, 6.1974e-03, -1.5432e-03, 1.5335e-03, 3.1239e-03),
    4: (-17.544, -2.1908e-02, -8.2592e-03, 1.6188e-02, 1.445e-02, 4.0467e-03, 2.4843e-05, -3.9403e-03),
    5: (-0.61976, -6.0566e-02, -1.0711e-02, -3.754e-03, 2.5694e-03, 8.2556e-03, 5.0754e-03, -5.0197e-03),
    6: (11.661, -2.1487e-02, 8.5956e-04, -1.2598e-02, 1.5356e-03, -2.3709e-03, -2.5081e-03, 8.0574e-03),
    7: (51.487, -4.0542e-02, 4.2048e-02, 1.5775e-02, -1.8219e-02, 1.5156e-03, -3.3839e-03, 3.0583e-03),
    8: (-41.109, -1.1114e-01, 5.2629e-02, -1.4059e-03, -1.4647e-03, -1.7809e-04, -3.7064e-04, 1.43e-04),
    9: (50.363, -7.2766e-02, -4.1584e-03, -2.199e-04, 3.4893e-03, -3.103e-04, 1.4384e-04, 3.2398e-04),
    10: (49.566, -2.6556e-02, 3.1784e-03, -3.6813e-03, 3.3736e-04, -2.2075e-05, -6.2036e-06, 4.4911e-06),
    11: (-0.33238, 2.8878e-02, 4.8255e-03, -1.8073e-03, 2.7956e-04, -7.9425e-07, -4.7216e-07, -2.8077e-07),
    12: (-2.8942, -4.0651e-02, 8.0104e-03, 1.6125e-04, -6.6803e-05, -7.0909e-06, 1.1842e-06, -2.9884e-08),
    13: (3.5115, -2.983e-02, 3.2106e-03, -2.9749e-04, 6.4763e-06, -4.0084e-06, 7.7541e-07, -4.1235e-08),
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
