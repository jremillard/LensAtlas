"""US11209619B2/embodiment-4: miniature camera lens, 3 elements, 2.191 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.191 / 2.2
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.067, None),  # 1: stop
    (1.293, 0.464, (1.5446, 56.04)),
    (108.454, 0.305, None),
    (-0.913, 0.158, (1.6614, 20.41)),
    (-1.121, 0.435, None),  # 5
    (1.039, 0.519, (1.5352, 56.12)),
    (1.149, 0.575, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-20.304, 1.2839e+00, -1.2545e+01, 1.1071e+02, -6.2417e+02, 1.9677e+03, -3.2447e+03, 2.2371e+03),
    3: (-995.36, -1.1468e+00, 1.273e+01, -1.5264e+02, 1.1778e+03, -5.3828e+03, 1.2672e+04, -1.1223e+04),
    4: (0.66734, -2.4032e+00, 2.6818e+01, -2.4804e+02, 1.799e+03, -7.2938e+03, 1.5786e+04, -1.4817e+04),
    5: (0.28559, -1.1299e+00, 2.5647e+00, 2.3713e+01, -1.4198e+02, 5.602e+02, -1.1627e+03, 8.6455e+02),
    6: (-4.8153, -2.7754e-01, -5.523e-02, 3.9195e-01, -3.1926e-01, 1.0108e-01, -9.0955e-03, -7.5401e-04),
    7: (-0.86872, -4.1545e-01, 6.1278e-02, 2.107e-01, -2.7059e-01, 1.5752e-01, -4.5628e-02, 5.187e-03),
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
