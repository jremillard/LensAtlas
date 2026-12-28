"""US11892604B2/embodiment-2: miniature camera lens, 8 elements, 8.251 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.251 / 2.4
HALF_FIELD = 21.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.527, None),  # 1: stop
    (2.88, 0.992, (1.5444, 55.82)),
    (-12.004, 0.085, None),
    (72.186, 0.331, (1.661, 20.53)),
    (-33.971, 0.058, None),  # 5
    (-16.439, 0.508, (1.5444, 55.82)),
    (-15.985, 0.087, None),
    (-4.083, 0.32, (1.64, 23.54)),
    (8.52, 0.102, None),
    (2.32, 0.742, (1.5661, 37.71)),  # 10
    (2.225, 1.095, None),
    (149.961, 0.408, (1.5444, 55.82)),
    (-37.474, 0.421, None),
    (-8.036, 0.849, (1.661, 20.53)),
    (-5.651, 0.452, None),  # 15
    (4.637, 0.593, (1.5346, 55.69)),
    (2.825, 0.324, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.972, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.29794, -7.2695e-04, 2.7415e-04, -6.8671e-04, 9.2216e-04, -8.2749e-04, 4.6199e-04, -1.5205e-04, 2.7399e-05, -2.0543e-06),
    3: (-57.494, 1.0023e-02, -1.6418e-02, 2.0783e-02, -1.7626e-02, 1.0774e-02, -4.4773e-03, 1.1679e-03, -1.6749e-04, 9.7736e-06),
    4: (-200.0, 1.9788e-02, -3.6287e-02, 4.1895e-02, -4.0319e-02, 3.0455e-02, -1.593e-02, 5.1689e-03, -9.2199e-04, 6.8639e-05),
    5: (42.545, 2.6141e-02, -5.5543e-02, 6.4671e-02, -5.9896e-02, 4.5103e-02, -2.419e-02, 8.1292e-03, -1.5054e-03, 1.1654e-04),
    6: (-97.035, 5.7173e-03, -3.2138e-02, 4.9705e-02, -4.3465e-02, 2.5735e-02, -9.5673e-03, 1.901e-03, -1.2073e-04, -8.9398e-06),
    7: (55.779, -4.0573e-02, 2.5588e-02, -9.0838e-03, 4.6405e-03, -6.9077e-03, 8.3101e-03, -5.1508e-03, 1.5534e-03, -1.8238e-04),
    8: (-14.513, 5.724e-02, -3.663e-02, 1.2948e-02, 5.4449e-03, -1.1814e-02, 1.0489e-02, -5.7807e-03, 1.7617e-03, -2.2075e-04),
    9: (30.296, 2.4378e-02, 8.6562e-02, -1.8945e-01, 2.6392e-01, -2.5666e-01, 1.7287e-01, -7.652e-02, 1.9935e-02, -2.303e-03),
    10: (-12.768, 2.1901e-02, 1.9947e-02, -5.1981e-02, 7.9613e-02, -7.9122e-02, 5.2926e-02, -2.2893e-02, 5.7843e-03, -6.4389e-04),
    11: (-7.5124, 6.6641e-02, -4.4656e-02, 4.1942e-02, -3.5705e-02, 2.4558e-02, -1.1455e-02, 3.0692e-03, -3.207e-04, -9.4754e-06),
    12: (-199.94, 1.5844e-02, -2.6898e-02, 2.8609e-02, -2.1548e-02, 1.1182e-02, -3.8917e-03, 8.6026e-04, -1.0873e-04, 6.0016e-06),
    13: (-189.51, 4.805e-02, -6.8495e-02, 5.7066e-02, -3.3164e-02, 1.336e-02, -3.6292e-03, 6.2786e-04, -6.219e-05, 2.6794e-06),
    14: (-85.657, 4.2119e-02, -6.4117e-02, 4.3835e-02, -2.2492e-02, 8.4444e-03, -2.2811e-03, 4.1759e-04, -4.5972e-05, 2.2794e-06),
    15: (1.4137, 4.703e-02, -4.7184e-02, 2.6694e-02, -1.0801e-02, 3.0967e-03, -6.1883e-04, 8.1846e-05, -6.3934e-06, 2.2157e-07),
    16: (-10.678, -3.0532e-02, -4.2383e-03, 6.4746e-03, -2.3808e-03, 4.9257e-04, -6.2533e-05, 4.8296e-06, -2.0917e-07, 3.9101e-09),
    17: (-11.537, -2.7257e-02, 1.2259e-03, 1.5042e-03, -5.912e-04, 1.185e-04, -1.4759e-05, 1.1779e-06, -5.5796e-08, 1.183e-09),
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
