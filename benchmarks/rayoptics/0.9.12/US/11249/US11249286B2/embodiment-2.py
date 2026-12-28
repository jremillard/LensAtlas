"""US11249286B2/embodiment-2: miniature camera lens, 6 elements, 3.543 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.543 / 2.8
HALF_FIELD = 41.975

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.663, 0.458, (1.5439, 55.95)),
    (120.555, 0.091, None),
    (-19.065, 0.54, (1.5439, 55.95)),
    (-7.688, 0.213, None),  # 5
    (-2.289, 0.3, (1.5672, 37.49)),
    (-1.128, 0.096, None),
    (-1.478, 0.282, (1.6713, 19.24)),
    (14.043, 0.156, None),
    (5.237, 0.739, (1.6713, 19.24)),  # 10
    (-3.109, 0.166, None),
    (13.483, 0.545, (1.5843, 28.25)),
    (1.314, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.356, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.4633, -8.9644e-02, 3.3611e-01, -1.7924e+00, 2.8674e+00, -4.6189e-01, 6.153e-01, -3.1637e+00, 0.0, 0.0),
    3: (0.0, -8.3778e-03, 2.489e-01, -1.7276e+00, 3.6528e+00, 8.0025e-02, 1.2113e+00, 7.3228e-04, 0.0, 0.0),
    4: (0.0, 3.9467e-02, -3.9707e-02, -5.4604e-01, 1.2574e+00, 1.5216e+00, -4.7496e-01, 1.6763e-03, 0.0, 0.0),
    5: (0.0, -3.3991e-02, -3.287e-01, 8.2463e-01, -1.9631e+00, -7.1504e-01, 2.6482e-01, 3.7822e+00, 0.0, 0.0),
    6: (0.48722, -1.2918e-01, 2.6753e-01, -3.3853e-01, -1.0271e-02, -6.5089e-01, -1.6191e+00, -1.0872e+00, 0.0, 0.0),
    7: (-4.8374, -1.3935e-01, 5.62e-02, 1.2948e-01, 1.279e-01, -2.5961e-01, -3.2022e-01, -2.2196e-03, 0.0, 0.0),
    8: (-9.4386, -1.7801e-01, 7.1378e-02, -9.8524e-01, 1.7487e+00, -2.4036e+00, 2.3649e+00, -7.7683e-01, 0.0, 0.0),
    9: (0.0, -1.3615e-01, -1.7151e-01, 5.2772e-01, -1.4015e+00, 1.869e+00, -1.3113e+00, 4.0219e-01, 0.0, 0.0),
    10: (0.0, 2.8631e-03, -3.7386e-01, 9.4371e-01, -1.5551e+00, 1.463e+00, -7.6176e-01, 1.6549e-01, 0.0, 0.0),
    11: (-6.2381, 1.8698e-01, -3.9805e-01, 4.1725e-01, -2.3789e-01, 7.4489e-02, -1.2012e-02, 7.7778e-04, 0.0, 0.0),
    12: (15.156, -1.3022e-01, -2.0982e-01, 2.655e-01, -1.018e-01, 1.4648e-03, 1.1035e-02, -3.6764e-03, 5.0894e-04, -2.6836e-05),
    13: (-3.0804, -2.4212e-01, 1.7492e-01, -9.718e-02, 3.9587e-02, -1.0992e-02, 1.8546e-03, -1.5795e-04, 3.0441e-06, 2.5867e-07),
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
