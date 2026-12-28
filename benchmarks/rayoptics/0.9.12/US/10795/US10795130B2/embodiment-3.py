"""US10795130B2/embodiment-3: miniature camera lens, 6 elements, 4.198 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.198 / 1.9
HALF_FIELD = 39.92

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.192, None),  # 1: stop
    (2.59, 0.324, (1.9719, 30)),
    (2.762, 0.051, None),
    (3.489, 0.521, (1.6073, 70)),
    (20.846, 0.038, None),  # 5
    (6.018, 0.469, (1.7087, 23.31)),
    (3.079, 0.198, None),
    (6.83, 0.352, (1.6861, 70)),
    (-26.276, 0.522, None),
    (-3.156, 0.254, (1.5721, 40)),  # 10
    (-7.791, 0.327, None),
    (1.176, 0.87, (1.5729, 54.53)),
    (1.157247, 0.644, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.64, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.4497, -1.3047045e-02, 4.392697e-03, -1.3740287e-02, 1.416535e-02, -9.82488e-03, 3.994769e-03, -9.16566e-04),
    3: (3.2375, -2.6447871e-02, -4.7561772e-02, 3.644208e-02, 3.760569e-03, -1.5016975e-02, 3.06664e-03, -1.11801e-03),
    4: (5.3512, 2.0047575e-02, -4.2082317e-02, 4.65405e-04, 4.3259206e-02, -2.2745223e-02, -3.74604e-04, -7.28711e-04),
    5: (242.29, -2.5331207e-02, 5.308792e-03, -1.2023667e-01, 7.9930629e-02, 1.648271e-02, -1.4858375e-02, -3.93874e-04),
    6: (18.175, -1.0501715e-01, 1.0160363e-02, -3.9618901e-02, -3.4682646e-02, 8.5886388e-02, -3.0930306e-02, 8.60372e-04),
    7: (-24.416, 6.63761e-04, 3.5287739e-02, -1.4655397e-01, 1.9746275e-01, -1.2650644e-01, 3.2580052e-02, -1.116377e-03),
    8: (-101.06, -2.5402862e-02, -5.230854e-03, 6.8701669e-02, -6.0287004e-02, -2.289212e-03, 2.6561733e-02, -1.0518298e-02),
    9: (5.4202, -1.1561624e-02, -7.3364736e-02, 1.2873958e-01, -9.6625278e-02, 4.1548075e-02, -7.573897e-03, -2.88794e-04),
    10: (-38.168, 9.3407949e-02, -2.9740442e-01, 3.9736016e-01, -4.3635572e-01, 3.0544698e-01, -1.1617745e-01, 1.7834403e-02),
    11: (11.469, -1.4311083e-01, 2.105844e-01, -2.6184248e-01, 1.7487262e-01, -6.5061666e-02, 1.27e-02, -9.6e-04),
    12: (-4.9394, -1.4311083e-01, 2.8841457e-02, -3.562479e-03, 3.21474e-05, 4.5e-05, 2.58e-06, -1.01e-06),
    13: (-3.7839, -1.2079599e-01, 1.7486438e-02, -2.70374e-03, 1.7721e-04, 2.19e-06, -7.36e-07, 1.61e-08),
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
