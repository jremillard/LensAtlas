"""US12055689B2/example-5: wide-angle lens, 7 elements, 4.9 mm, f/1.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 4.9 / 1.8
HALF_FIELD = 46.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.4898, 0.3, (1.614, 25.59)),  # 1
    (36.3532, 0.03, None),
    (2.4018, 0.6356, (1.544, 55.93)),
    (4.6711, 0.155, None),
    (0.0, 0.2763, None),  # 5: stop
    (8.1856, 0.6569, (1.535, 55.69)),
    (-5.7377, 0.8255, None),
    (-1.9361, 0.3014, (1.614, 25.59)),
    (-5.9992, 0.0319, None),
    (12.8639, 0.9858, (1.544, 55.93)),  # 10
    (-2.5567, 0.0361, None),
    (2.8945, 0.4986, (1.614, 25.59)),
    (2.6049, 0.7895, None),
    (4.0906, 0.4565, (1.535, 55.69)),
    (1.7198, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.5087, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (53.56298, 5.052871e-02, -4.791477e-03, -5.880496e-03, 8.322191e-03, -5.57967e-03, 2.141733e-03, -4.672771e-04, 4.973295e-05, -1.712477e-06),
    2: (0.0, 7.928432e-03, 1.39958e-01, -2.426982e-01, 2.670505e-01, -1.873594e-01, 8.264067e-02, -2.162849e-02, 2.970687e-03, -1.593007e-04),
    3: (0.1204705, -7.950879e-02, 1.67493e-01, -2.769966e-01, 2.948204e-01, -1.954542e-01, 7.42609e-02, -1.20492e-02, -7.986147e-04, 3.955795e-04),
    4: (3.471891, -3.991206e-02, -3.116163e-03, 3.404093e-02, -8.691173e-02, 1.222561e-01, -1.058468e-01, 5.719658e-02, -1.775719e-02, 2.464381e-03),
    6: (-3.521729, -2.060846e-02, -3.886534e-03, -2.008565e-02, 3.904855e-02, -5.37247e-02, 4.748503e-02, -2.589258e-02, 7.891467e-03, -9.824896e-04),
    7: (0.7526409, -2.170704e-02, -3.511393e-02, 6.840167e-02, -1.244233e-01, 1.461846e-01, -1.096449e-01, 5.065888e-02, -1.313046e-02, 1.466502e-03),
    8: (0.08908485, 1.429118e-03, -5.464206e-02, 8.44073e-02, -5.466018e-02, 2.549171e-02, -7.466965e-03, 7.13445e-04, 1.897404e-04, -4.069292e-05),
    9: (3.455697, 1.530665e-02, -1.558257e-01, 2.045465e-01, -1.559885e-01, 8.226311e-02, -2.905823e-02, 6.423714e-03, -7.982484e-04, 4.252532e-05),
    10: (0.0, 3.764678e-02, -7.893443e-02, 7.229985e-02, -4.275888e-02, 1.667969e-02, -4.217348e-03, 6.616691e-04, -5.831342e-05, 2.188421e-06),
    11: (-0.5634145, 5.82382e-02, -1.696326e-02, 4.341936e-03, -2.168215e-03, 8.4285e-04, -1.760793e-04, 2.058467e-05, -1.34877e-06, 4.008583e-08),
    12: (-3.594268, 2.963558e-02, -4.778027e-02, 2.282992e-02, -6.969031e-03, 1.326868e-03, -1.514142e-04, 9.152313e-06, -1.934435e-07, -1.982224e-09),
    13: (-5.521434, 3.12238e-02, -4.053886e-02, 1.802344e-02, -5.105223e-03, 9.507143e-04, -1.15706e-04, 8.883928e-06, -3.905995e-07, 7.478618e-09),
    14: (-0.1977673, -1.101124e-01, 2.216355e-02, -3.144255e-03, 4.239602e-04, -4.766791e-05, 3.649376e-06, -1.714642e-07, 4.44978e-09, -4.893501e-11),
    15: (-4.023835, -6.942415e-02, 1.95548e-02, -3.903507e-03, 5.51632e-04, -5.275593e-05, 3.268986e-06, -1.244779e-07, 2.636372e-09, -2.374848e-11),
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
