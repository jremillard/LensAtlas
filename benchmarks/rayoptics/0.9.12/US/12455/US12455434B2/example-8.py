"""US12455434B2/example-8: miniature camera lens, 8 elements, 7.575 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 7.575 / 2.22
HALF_FIELD = 37.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.318, None),  # 1: stop
    (2.626, 0.661, (1.544, 56.44)),
    (7.7, 0.045, None),
    (3.865, 0.235, (1.671, 19.24)),
    (2.827, 0.24, None),  # 5
    (6.055, 0.664, (1.544, 56.44)),
    (25.932, 0.664, None),
    (-33.767, 0.287, (1.544, 56.44)),
    (-43.134, 0.925, None),
    (-4.531, 0.282, (1.671, 19.24)),  # 10
    (-4.863, 0.053, None),
    (-10.64, 0.528, (1.535, 55.69)),
    (-59.985, 0.159, None),
    (6.76, 0.482, (1.535, 55.69)),
    (5.857, 0.137, None),  # 15
    (2.471, 0.689, (1.535, 55.69)),
    (2.032, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 1.397, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.7894798, 2.187424e-03, 4.836847e-03, -1.016307e-04, -6.514145e-03, 8.256604e-03, -4.948544e-03, 1.612745e-03, -2.745124e-04, 1.869606e-05),
    3: (0.0, -2.257754e-02, 4.627302e-02, -3.555768e-02, 8.86818e-03, 8.247677e-03, -8.521359e-03, 3.502239e-03, -7.270678e-04, 6.176401e-05),
    4: (-1.130651, -4.569648e-02, 5.229756e-02, -4.233699e-02, 1.406286e-02, 6.570603e-03, -8.385067e-03, 3.498121e-03, -7.031838e-04, 5.677106e-05),
    5: (-3.321557, -5.721946e-03, 1.61217e-02, -3.353139e-02, 5.8453e-02, -6.36104e-02, 4.274878e-02, -1.699102e-02, 3.632925e-03, -3.216324e-04),
    6: (0.0, 2.139882e-02, -1.649505e-02, 3.057094e-02, -2.190177e-02, 3.291001e-03, 6.578589e-03, -4.79786e-03, 1.312491e-03, -1.304998e-04),
    7: (0.0, -5.495915e-03, 2.807159e-02, -5.748246e-02, 7.225053e-02, -5.13762e-02, 1.90975e-02, -2.156879e-03, -6.645505e-04, 1.653595e-04),
    8: (0.0, -4.60711e-02, 2.984651e-03, -1.158149e-02, 1.430794e-02, -9.411554e-03, 1.199273e-03, 2.121981e-03, -1.165998e-03, 1.851254e-04),
    9: (0.0, -4.333226e-02, 1.066593e-02, -8.484502e-03, -6.694821e-03, 1.906652e-02, -1.664668e-02, 7.495849e-03, -1.747217e-03, 1.676287e-04),
    10: (0.0, -7.413701e-02, 4.251289e-02, -1.869165e-02, -1.115631e-03, 6.980483e-03, -4.007749e-03, 1.007859e-03, -1.028962e-04, 1.14843e-06),
    11: (0.0, -7.08322e-02, 4.851381e-02, -2.652446e-02, 4.898533e-03, 3.375055e-03, -2.487609e-03, 6.954686e-04, -9.298546e-05, 4.929084e-06),
    12: (0.0, 3.044451e-02, -6.47349e-04, -1.326786e-02, 8.012377e-03, -2.662125e-03, 5.704404e-04, -8.132845e-05, 6.862196e-06, -2.428144e-07),
    13: (0.0, -1.857094e-03, 1.617743e-02, -9.973522e-03, 2.421921e-03, -2.288408e-04, -1.647119e-05, 6.105713e-06, -5.527009e-07, 1.767464e-08),
    14: (-0.1655375, -2.558509e-02, 1.006031e-02, -6.607526e-03, 2.217446e-03, -4.585846e-04, 5.898945e-05, -4.487324e-06, 1.837032e-07, -3.124579e-09),
    15: (0.0, -2.872437e-03, -2.114256e-03, -1.539477e-03, 7.344383e-04, -1.543798e-04, 1.813688e-05, -1.208834e-06, 4.267634e-08, -6.193678e-10),
    16: (-1.185903, -1.025527e-01, 3.080702e-02, -7.603152e-03, 1.256615e-03, -1.310195e-04, 8.550576e-06, -3.398538e-07, 7.54617e-09, -7.203295e-11),
    17: (-4.688516, -5.195292e-02, 1.29014e-02, -2.665344e-03, 3.707328e-04, -3.272975e-05, 1.818428e-06, -6.210307e-08, 1.195999e-09, -9.90324e-12),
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
