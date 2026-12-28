"""US10274699B1/embodiment-2: miniature camera lens, 6 elements, 4.204 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.204 / 2
HALF_FIELD = 39.875

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.768, None),  # 1: stop
    (2.579, 0.633, (1.4974, 56.04)),
    (3.306, 0.098, None),
    (2.387, 0.379, (1.95, 70)),
    (4.036, 0.361, None),  # 5
    (-41.479, 0.374, (1.676132, 24.26)),
    (-41.479, 0.167, None),
    (-2.772, 0.767, (1.480228, 70)),
    (-1.702, 0.106, None),
    (-3.898, 0.437, (1.64277, 25)),  # 10
    (-5.276, 0.27, None),
    (2.197, 0.743, (2.057878, 34.89)),
    (1.335515, 0.567, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.542, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.17624, -2.0004142e-02, 6.555162e-03, -1.8082446e-02, 1.3844307e-02, -6.835989e-03, 1.706186e-03, -1.36e-05),
    3: (-8.0212, -9.5674e-02, 2.6621064e-02, 1.5294603e-02, -3.634345e-03, -1.3731412e-02, 1.2074289e-02, 6.55773e-04),
    4: (-4.6532, -8.329667e-03, -2.1412634e-02, 2.0017163e-02, 4.5591959e-02, -7.2152985e-02, 3.8170665e-02, -1.1032e-04),
    5: (12.434, -4.9040532e-02, -5.1962785e-02, -2.6381471e-02, 7.0201971e-02, -7.7633717e-02, 3.4221114e-02, -3.83e-03),
    6: (1371.2, -7.9717655e-02, -5.4848386e-02, -7.5257942e-02, -1.1547118e-02, 3.1962923e-02, 1.685988e-03, 9.99102e-04),
    7: (-514.73, -2.808545e-02, 6.628622e-02, -1.5795923e-01, 1.7011739e-01, -9.4641562e-02, 2.0322826e-02, -1.45948e-04),
    8: (2.3012, 1.7645008e-02, 6.1624026e-02, 6.7010003e-02, -6.1995491e-02, -1.2980092e-02, 2.4048708e-02, -5.68e-03),
    9: (-0.24984, -2.652391e-03, -7.6045439e-02, 1.3021537e-01, -1.003098e-01, 4.0155164e-02, -4.892559e-03, 3.42e-05),
    10: (-28.625, 7.857159e-02, -2.235707e-01, 3.7476056e-01, -4.5131252e-01, 3.094781e-01, -1.11e-01, 1.6127719e-02),
    11: (-10.224, -1.014476e-01, 2.2271127e-01, -2.7133955e-01, 1.7587764e-01, -6.466264e-02, 1.264369e-02, -1.01e-03),
    12: (-26.308, -1.014476e-01, 3.2791479e-02, -2.419589e-03, -2.16596e-04, 1.89903e-05, 7.52689e-06, -1.11e-06),
    13: (-10.656, -1.366642e-01, 1.7949835e-02, -3.244164e-03, 3.4e-04, -1.86e-05, 3.78e-07, -4.21e-09),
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
