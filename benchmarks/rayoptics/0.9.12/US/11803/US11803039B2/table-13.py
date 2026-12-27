"""US11803039B2/table-13: wide-angle lens, 6 elements, 2.262 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.262 / 2.04
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.946, None),  # 1: stop
    (-3.87, 0.361, (1.5444, 55.82)),
    (7.933, 0.93, None),
    (2.149, 0.25, (1.6153, 25.94)),
    (3.85, 0.44, None),  # 5
    (3.629, 0.563, (1.4705, 66)),
    (-3.215, 0.338, None),
    (7.872, 0.25, (1.67, 19.39)),
    (3.411, 0.182, None),
    (-23.169, 1.293, (1.5444, 55.82)),  # 10
    (-0.908, 0.05, None),
    (2.9, 0.55, (1.5876, 29.04)),
    (0.801, 0.738, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.384, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-54.403, 1.2149e-01, -7.093e-02, 3.405e-02, -1.1843e-02, 2.8594e-03, -4.56e-04, 4.4466e-05, -2.2522e-06, 3.7462e-08),
    3: (14.356, 2.4837e-01, -1.9528e-01, 1.7472e-01, -1.365e-01, 8.2994e-02, -3.5756e-02, 9.5799e-03, -1.3964e-03, 8.4154e-05),
    4: (-26.164, 2.8218e-01, -8.0568e-01, 1.6552e+00, -2.9456e+00, 3.3996e+00, -2.3608e+00, 9.6918e-01, -2.1882e-01, 2.1064e-02),
    5: (-7.5836, 1.043e-02, -1.5545e-01, 5.9484e-01, -2.3791e+00, 5.2831e+00, -6.8183e+00, 5.3368e+00, -2.3759e+00, 4.6883e-01),
    6: (0.0, 2.3775e-02, -1.2672e-01, 1.0683e+00, -5.8781e+00, 1.947e+01, -3.9988e+01, 4.9253e+01, -3.3269e+01, 9.3164e+00),
    7: (-5.5085, -1.2913e-01, 6.119e-02, -2.6883e-01, 8.5369e-01, -2.5505e+00, 5.3597e+00, -7.1774e+00, 5.377e+00, -1.7596e+00),
    8: (0.0, -3.33e-01, 3.3842e-01, -1.124e+00, 2.6024e+00, -4.0224e+00, 3.7333e+00, -1.7355e+00, 1.6852e-01, 9.0567e-02),
    9: (-43.157, -1.2518e-01, 6.9155e-02, -1.324e-01, 2.6095e-01, -3.1521e-01, 2.4339e-01, -1.1475e-01, 2.9745e-02, -3.2363e-03),
    10: (26.393, -1.9266e-02, -3.7418e-03, 3.2973e-02, -3.2349e-02, 1.5337e-02, -3.7921e-03, 3.6853e-04, 1.5126e-05, -3.6415e-06),
    11: (-3.6227, -8.832e-02, 2.7678e-03, 4.0294e-02, -4.404e-02, 2.8268e-02, -1.0493e-02, 2.1925e-03, -2.4078e-04, 1.0855e-05),
    12: (-0.24259, -1.3893e-01, 2.2482e-02, 7.3754e-03, -6.0695e-03, 1.8822e-03, -3.2464e-04, 3.2431e-05, -1.7595e-06, 4.0213e-08),
    13: (-4.2576, -5.9485e-02, 1.843e-02, -4.1871e-03, 6.3782e-04, -6.6414e-05, 4.626e-06, -2.0242e-07, 4.9559e-09, -5.1372e-11),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
