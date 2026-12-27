"""US10942338B2/example-2: wide-angle lens, 5 elements, 1.76 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 1.76 / 2.3
HALF_FIELD = 60.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.3148, (1.535, 55.66)),  # 1
    (1.6542, 0.4688, None),
    (0.0, 0.0011, None),  # 3: stop
    (4.048, 0.6778, (1.544, 55.86)),
    (-1.128, 0.05, None),  # 5
    (2.7971, 0.23, (1.661, 20.37)),
    (1.5654, 0.2015, None),
    (-7.5687, 0.8643, (1.535, 55.66)),
    (-0.6959, 0.2595, None),
    (7.6208, 0.31, (1.661, 20.37)),  # 10
    (0.899, 0.2156, None),
    (0.0, 0.11, (1.517, 64.2)),
    (0.0, 0.6916, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 4.654379e-01, -3.818411e-01, 2.270034e-01, 1.666373e-02, -7.695727e-02, 0.0, 0.0),
    2: (0.0, 9.214608e-01, 1.987624e-01, 8.733486e-01, -2.371458e+00, 1.728032e+01, 0.0, 0.0),
    4: (0.0, -4.273832e-02, 8.005231e-01, -4.465986e+00, 7.433833e+00, 1.77e-14, 0.0, 0.0),
    5: (0.0, 2.126795e-02, -8.592728e-01, 2.534736e+00, -2.872225e+00, 1.7834e-12, 0.0, 0.0),
    6: (0.0, -3.234927e-01, -5.946656e-01, 2.750419e+00, -6.169858e+00, 7.708193e+00, -4.649151e+00, 0.0),
    7: (0.0, -3.218384e-01, 9.876335e-02, 8.165333e-02, -1.269022e-01, -8.947142e-04, 3.8571e-12, 0.0),
    8: (0.0, 1.037902e-01, 3.379147e-02, -9.341161e-03, -1.246479e-02, -2.401116e-02, 5.063288e-02, -2.125843e-02),
    9: (-2.669377, -5.325785e-02, -8.471565e-03, -4.795263e-02, 1.016441e-01, 2.429943e-03, 9.414709e-03, -1.319167e-02),
    10: (0.0, -1.27577e-01, -8.210974e-02, 3.659173e-03, 7.824618e-03, 3.90524e-03, 7.661677e-04, -5.847351e-04),
    11: (-6.588652, -1.27129e-01, 3.286294e-02, -1.019513e-02, 1.882715e-03, 2.137074e-04, -1.282882e-04, 8.277415e-06),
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
