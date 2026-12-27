"""US10678020B2/example-3: miniature camera lens, 6 elements, 4.95 mm, f/2.3. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.95 / 2.3
HALF_FIELD = 18.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.7482, 0.8942, (1.544, 55.86)),  # 1
    (-4.5726, 0.04, None),
    (132.2669, 0.207, (1.661, 20.37)),  # 3: stop
    (3.6, 0.2, None),
    (18.1383, 0.3642, (1.535, 55.66)),  # 5
    (18.0502, 0.7476, None),
    (-2.998, 0.213, (1.544, 55.86)),
    (-39.1973, 0.3124, None),
    (13.8817, 0.3539, (1.661, 20.37)),
    (-10.5054, 0.07, None),  # 10
    (-5.132, 0.5021, (1.535, 55.66)),
    (10.483, 0.0101, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.8137, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.65817, 2.62123e-02, -1.860909e-03, -9.541409e-03, 1.429125e-02, -1.151462e-02, 5.12161e-03, -9.209958e-04),
    2: (-10.46659, 1.270284e-02, 1.488725e-01, -3.05583e-01, 3.304381e-01, -2.057247e-01, 6.893918e-02, -9.304175e-03),
    3: (0.0, 1.195607e-02, 2.272704e-01, -2.410696e-01, -1.082214e-01, 4.451042e-01, -3.833937e-01, 1.199775e-01),
    4: (-2.358967, 6.743211e-02, 1.453684e-01, 1.829561e-01, -9.230553e-01, 1.340656e+00, -1.069235e+00, 4.166469e-01),
    5: (0.0, 1.214149e-01, 7.793503e-02, -5.909296e-04, -1.504283e-01, 7.64741e-02, 0.0, 0.0),
    6: (0.0, -8.820284e-04, 2.400965e-02, -9.379072e-02, 3.142787e-02, -3.799053e-02, 0.0, 0.0),
    7: (9.673547, -2.502225e-01, 4.990274e-01, -1.924435e-01, -3.549282e-01, 1.436517e-01, 0.0, 0.0),
    8: (98.99756, -3.163239e-01, 5.705373e-01, -3.488634e-02, -4.123792e-01, 2.004521e-01, 0.0, 0.0),
    9: (0.0, -1.530626e-01, -2.999588e-01, 7.921745e-01, -9.765142e-01, 6.146528e-01, -1.506038e-01, 0.0),
    10: (71.37419, -5.853174e-02, -2.994899e-01, 5.170956e-01, -4.199935e-01, 1.756842e-01, -2.698906e-02, 0.0),
    11: (8.042867, -1.911985e-01, 1.308913e-01, 4.024057e-02, -5.110691e-02, 1.033988e-02, 0.0, 0.0),
    12: (0.4566465, -2.01796e-01, 1.666859e-01, -1.025963e-01, 3.504971e-02, -5.775045e-03, 0.0, 0.0),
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
# From surface 12, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[11:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
