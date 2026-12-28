"""US11333854B2/table-9: miniature camera lens, 7 elements, 4.488 mm, f/1.44. RayOptics 0.9.12.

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
EPD = 4.488 / 1.44
HALF_FIELD = 40.25

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.644, None),  # 1: stop
    (1.937, 1.278, (1.4342, 94.95)),
    (22.857, 0.048, None),
    (6.856, 0.226, (1.67, 19.39)),
    (4.656, 0.372, None),  # 5
    (-18.158, 0.214, (1.661, 20.53)),
    (-10.901, 0.069, None),
    (5.74, 0.333, (1.5444, 55.82)),
    (5.147, 0.377, None),
    (-6.843, 0.409, (1.5444, 55.82)),  # 10
    (-2.119, 0.067, None),
    (6.259, 0.435, (1.661, 20.53)),
    (5.501, 0.589, None),
    (-3.562, 0.294, (1.5444, 55.82)),
    (4.091, 0.525, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.103, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    2: (-0.44021, 1.4142e-03, 1.0279e-02, -1.9388e-02, 1.3777e-02, -4.2213e-03, 3.3743e-04, 2.7034e-05, 0.0),
    3: (223.71, 1.3773e-01, -3.785e-01, 4.308e-01, -2.8223e-01, 1.0925e-01, -2.3423e-02, 2.141e-03, 0.0),
    4: (18.842, 1.4868e-01, -4.1047e-01, 5.0525e-01, -3.8274e-01, 1.8411e-01, -5.0924e-02, 6.1229e-03, 0.0),
    5: (9.2379, 7.6352e-02, -2.0747e-01, 3.3771e-01, -4.4311e-01, 3.7956e-01, -1.7743e-01, 3.4152e-02, 0.0),
    6: (-231.6, 1.4575e-01, -3.7963e-01, 6.1044e-01, -6.6998e-01, 3.9649e-01, -1.1807e-01, 1.5516e-02, 0.0),
    7: (-25.341, 3.0053e-01, -1.0327e+00, 2.0834e+00, -2.6557e+00, 2.0678e+00, -9.8053e-01, 2.6638e-01, -3.1829e-02),
    8: (0.0, 1.1443e-01, -6.0318e-01, 1.0248e+00, -9.6573e-01, 5.0089e-01, -1.3182e-01, 1.3605e-02, 0.0),
    9: (0.0, -4.899e-02, 3.5394e-02, -1.6122e-01, 2.4358e-01, -1.9676e-01, 8.9223e-02, -2.1333e-02, 2.0974e-03),
    10: (-332.81, -3.2767e-02, 2.1687e-01, -2.8412e-01, 1.9332e-01, -7.7367e-02, 1.6357e-02, -1.3931e-03, 0.0),
    11: (-12.568, -1.6023e-01, 4.3628e-01, -5.2143e-01, 3.8058e-01, -1.7904e-01, 5.1454e-02, -8.0894e-03, 5.291e-04),
    12: (-362.38, -5.4745e-03, 5.2551e-02, -1.0793e-01, 8.6262e-02, -4.1832e-02, 1.1622e-02, -1.6364e-03, 8.9738e-05),
    13: (-84.686, -1.1929e-02, 6.1263e-03, -4.8317e-03, -2.4977e-03, 2.2059e-03, -6.1667e-04, 7.9668e-05, -3.9696e-06),
    14: (-0.17407, -1.1079e-01, 5.9562e-02, -2.3574e-02, 9.2428e-03, -2.4829e-03, 3.869e-04, -3.1751e-05, 1.0649e-06),
    15: (-7.2236, -1.1958e-01, 5.7196e-02, -2.148e-02, 5.6439e-03, -9.2135e-04, 8.7018e-05, -4.288e-06, 8.3062e-08),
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
