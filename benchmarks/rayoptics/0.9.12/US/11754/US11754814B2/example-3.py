"""US11754814B2/example-3: miniature camera lens, 5 elements, 2.69 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 2.69 / 2
HALF_FIELD = 42.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.095, None),  # 1: stop
    (1.7241, 0.6394, (1.544, 55.86)),
    (24.5198, 0.2645, None),
    (-7.0905, 0.3826, (1.671, 19.45)),
    (-159.8378, 0.2036, None),  # 5
    (-2.4555, 0.4843, (1.544, 55.86)),
    (-0.9741, 0.0418, None),
    (8.6888, 0.29, (1.671, 19.48)),
    (4.3039, 0.2078, None),
    (1.0679, 0.33, (1.544, 55.86)),  # 10
    (0.6611, 0.4, None),
    (0.0, 0.21, (1.563, 51.3)),
    (0.0, 0.3964, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -3.992709e-02, 9.175217e-02, -6.2853085e-01, 1.288895e+00, -1.211958e+00, 1.500982e-03, 0.0, 0.0, 0.0),
    3: (0.0, -1.733135e-01, -8.4132886e-02, -1.526177e-01, -1.551019e-01, 5.828682e-01, -4.717218e-01, 0.0, 0.0, 0.0),
    4: (0.0, -3.877875e-01, 3.007925e-01, -1.803132e+00, 2.795328e+00, -1.09987e+00, -1.661425e-01, 0.0, 0.0, 0.0),
    5: (0.0, -2.742323e-01, 6.336667e-01, -1.338173e+00, 1.427221e+00, -7.8553776e-01, 1.8e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.22101e-01, 1.150857e+00, -5.567719e-01, -2.112198e+00, 3.973062e+00, -2.872331e+00, 7.8268e-01, 0.0, 0.0),
    7: (-4.118862, -6.471027e-01, 1.754452e+00, -3.222746e+00, 4.293519e+00, -3.542476e+00, 1.564534e+00, -2.726496e-01, 0.0, 0.0),
    8: (-1.0, 2.256261e-01, -2.302546e-01, -2.277997e-01, 5.692864e-01, -4.642349e-01, 1.9135095e-01, -2.878091e-02, 0.0, 0.0),
    9: (0.0, 3.577367e-01, -7.97484e-01, 8.431325e-01, -5.876331e-01, 2.742723e-01, -8.606225e-02, 1.821358e-02, -2.431615e-03, 1.5358025e-04),
    10: (-10.56317, -7.956763e-02, -1.959566e-01, 2.159353e-01, -9.658822e-02, 2.356055e-02, -3.119005e-03, 1.798368e-04, 1.581286e-06, -4.577922e-07),
    11: (-4.1719375, -1.649996e-01, 4.433314e-02, 1.560209e-02, -2.565796e-02, 1.480276e-02, -4.88318e-03, 8.269084e-04, -7.533516e-05, 2.716481e-06),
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
