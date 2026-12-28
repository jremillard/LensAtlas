"""US11487090B2/embodiment-2: miniature camera lens, 5 elements, 3.488 mm, f/2.05. RayOptics
0.9.12.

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
EPD = 3.488 / 2.05
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.232, None),  # 1: stop
    (1.428, 0.49, (1.5444, 55.82)),
    (6.935, 0.048, None),
    (3.281, 0.222, (1.661, 20.53)),
    (1.864, 0.385, None),  # 5
    (-40.571, 0.378, (1.5444, 55.82)),
    (-15.025, 0.421, None),
    (-8.629, 0.522, (1.5444, 55.82)),
    (-1.091, 0.359, None),
    (-5.038, 0.306, (1.5346, 55.69)),  # 10
    (1.293, 0.372, None),
    (0.0, 0.3, (1.5168, 64.21)),
    (0.0, 0.455, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.29642, 1.0617e-02, -4.0512e-01, 3.4048e+00, -1.5523e+01, 4.1622e+01, -6.8785e+01, 6.931e+01, -3.9302e+01, 9.5463e+00),
    3: (29.969, -2.4445e-01, 1.55e-01, 4.5068e+00, -2.8861e+01, 9.3653e+01, -1.859e+02, 2.2637e+02, -1.5596e+02, 4.6551e+01),
    4: (-67.063, -1.3347e-01, 7.1282e-01, -3.5936e+00, 2.0489e+01, -7.4629e+01, 1.5923e+02, -1.9626e+02, 1.2871e+02, -3.4492e+01),
    5: (-3.7918, -1.3357e-01, 1.3081e+00, -7.9783e+00, 3.9883e+01, -1.3032e+02, 2.6895e+02, -3.375e+02, 2.3514e+02, -6.9915e+01),
    6: (98.699, -2.7126e-01, 1.011e+00, -9.2384e+00, 4.4844e+01, -1.3371e+02, 2.4887e+02, -2.8375e+02, 1.8172e+02, -4.962e+01),
    7: (165.2, -1.3845e-01, -2.1374e-01, -3.6812e-02, 3.0392e+00, -1.2971e+01, 2.606e+01, -2.8303e+01, 1.5945e+01, -3.617e+00),
    8: (6.8284, -5.9005e-02, 2.0656e-01, -6.9476e-01, 1.3056e+00, -1.5286e+00, 1.0879e+00, -4.5304e-01, 1.0092e-01, -9.2738e-03),
    9: (-5.8131, -2.6442e-01, 4.6759e-01, -5.9521e-01, 6.1181e-01, -4.1482e-01, 1.7447e-01, -4.4526e-02, 6.4142e-03, -4.0671e-04),
    10: (-0.96528, -3.1722e-01, 3.4758e-01, -2.6439e-01, 1.5503e-01, -6.1736e-02, 1.5729e-02, -2.4566e-03, 2.1474e-04, -8.0582e-06),
    11: (-9.0568, -1.9701e-01, 1.6932e-01, -1.0868e-01, 4.6602e-02, -1.2863e-02, 2.1123e-03, -1.7016e-04, 2.0211e-06, 3.6664e-07),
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
