"""US12019213B2/embodiment-2: miniature camera lens, 8 elements, 8.64 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.64 / 2.4
HALF_FIELD = 20.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.428, None),  # 1: stop
    (2.923, 1.005, (1.5444, 55.82)),
    (-10.114, 0.084, None),
    (83.786, 0.313, (1.661, 20.53)),
    (-37.481, 0.073, None),  # 5
    (-12.807, 0.442, (1.5444, 55.82)),
    (-14.86, 0.101, None),
    (-4.07, 0.293, (1.64, 23.54)),
    (8.665, 0.115, None),
    (2.295, 0.802, (1.5661, 37.71)),  # 10
    (2.158, 1.43, None),
    (-13.052, 0.395, (1.5444, 55.82)),
    (-10.569, 0.373, None),
    (-8.699, 0.878, (1.661, 20.53)),
    (-5.26, 0.314, None),  # 15
    (4.3, 0.519, (1.5346, 55.69)),
    (2.774, 0.728, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.743, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.29379, -6.5683e-04, 2.5965e-04, -6.8891e-04, 9.2215e-04, -8.2742e-04, 4.62e-04, -1.5205e-04, 2.7396e-05, -2.056e-06),
    3: (-55.612, 1.0018e-02, -1.6412e-02, 2.0784e-02, -1.7626e-02, 1.0774e-02, -4.4773e-03, 1.1679e-03, -1.6749e-04, 9.7755e-06),
    4: (-97.412, 1.9852e-02, -3.6278e-02, 4.1898e-02, -4.0318e-02, 3.0455e-02, -1.5929e-02, 5.1689e-03, -9.2198e-04, 6.8642e-05),
    5: (56.121, 2.606e-02, -5.5557e-02, 6.4668e-02, -5.9896e-02, 4.5103e-02, -2.419e-02, 8.1291e-03, -1.5055e-03, 1.1656e-04),
    6: (-99.0, 5.7155e-03, -3.2149e-02, 4.97e-02, -4.3467e-02, 2.5735e-02, -9.5673e-03, 1.9011e-03, -1.2071e-04, -8.9456e-06),
    7: (54.461, -4.0528e-02, 2.563e-02, -9.0591e-03, 4.6506e-03, -6.9035e-03, 8.3104e-03, -5.151e-03, 1.5534e-03, -1.8225e-04),
    8: (-14.62, 5.7255e-02, -3.6647e-02, 1.2934e-02, 5.4398e-03, -1.1814e-02, 1.0491e-02, -5.7797e-03, 1.7619e-03, -2.2092e-04),
    9: (30.312, 2.4412e-02, 8.6566e-02, -1.8945e-01, 2.6392e-01, -2.5666e-01, 1.7286e-01, -7.6526e-02, 1.9932e-02, -2.3025e-03),
    10: (-12.608, 2.1716e-02, 1.9882e-02, -5.2001e-02, 7.9603e-02, -7.9128e-02, 5.2924e-02, -2.2895e-02, 5.7828e-03, -6.4535e-04),
    11: (-7.1876, 6.7133e-02, -4.4652e-02, 4.1886e-02, -3.5719e-02, 2.4565e-02, -1.1446e-02, 3.0736e-03, -3.2112e-04, -1.2899e-05),
    12: (43.375, 1.5759e-02, -2.6777e-02, 2.863e-02, -2.1546e-02, 1.1182e-02, -3.8917e-03, 8.6029e-04, -1.0869e-04, 6.0269e-06),
    13: (7.5827, 4.773e-02, -6.859e-02, 5.7053e-02, -3.3164e-02, 1.3361e-02, -3.6289e-03, 6.2792e-04, -6.2185e-05, 2.6779e-06),
    14: (-86.862, 4.2733e-02, -6.401e-02, 4.386e-02, -2.2486e-02, 8.4452e-03, -2.281e-03, 4.1759e-04, -4.5973e-05, 2.2796e-06),
    15: (1.2025, 4.7055e-02, -4.7156e-02, 2.6699e-02, -1.0801e-02, 3.0967e-03, -6.1883e-04, 8.1845e-05, -6.3936e-06, 2.2151e-07),
    16: (-10.201, -3.031e-02, -4.2465e-03, 6.4744e-03, -2.3808e-03, 4.9257e-04, -6.2533e-05, 4.8296e-06, -2.0917e-07, 3.9099e-09),
    17: (-11.793, -2.6675e-02, 1.2397e-03, 1.5048e-03, -5.9121e-04, 1.1849e-04, -1.476e-05, 1.1779e-06, -5.5797e-08, 1.1829e-09),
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
