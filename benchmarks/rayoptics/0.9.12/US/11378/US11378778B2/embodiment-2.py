"""US11378778B2/embodiment-2: miniature camera lens, 6 elements, 3.499 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.499 / 1.8
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.31, None),  # 1: stop
    (1.725, 0.495, (1.5445, 55.99)),
    (-42.708, 0.06, None),
    (40.41, 0.22, (1.6614, 20.41)),
    (4.996, 0.334, None),  # 5
    (-4.22, 0.52, (1.5445, 55.99)),
    (-2.529, 0.06, None),
    (11.99, 0.25, (1.6355, 23.97)),
    (3.219, 0.24, None),
    (-7.985, 0.965, (1.5445, 55.99)),  # 10
    (-1.159, 0.363, None),
    (32.803, 0.497, (1.5352, 56.12)),
    (1.11, 0.555, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.133, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.12811, 6.8987e-04, 3.9772e-02, -3.4828e-02, 2.2057e-02, 0.0, 0.0, 0.0),
    3: (-10.0, 1.7797e-01, -3.3324e-01, 4.9196e-01, -4.5499e-01, 1.8483e-01, 0.0, 0.0),
    4: (90.0, 1.8708e-01, -4.3224e-01, 5.7176e-01, -4.9626e-01, 2.1315e-01, 0.0, 0.0),
    5: (11.288, 5.961e-02, -3.0096e-01, 5.0118e-01, -5.5953e-01, 2.9117e-01, 0.0, 0.0),
    6: (-1.7783, -8.9079e-03, -2.3965e-01, 3.3015e-01, -4.0497e-01, 2.1458e-01, 0.0, 0.0),
    7: (-2.8167, -7.3841e-02, -2.8715e-02, -2.2504e-02, 2.6873e-02, 0.0, 0.0, 0.0),
    8: (90.0, -3.6649e-01, 3.0454e-01, -3.313e-01, 1.6166e-01, -2.4529e-02, 0.0, 0.0),
    9: (-5.9994, -3.1894e-01, 2.7566e-01, -1.8948e-01, 7.5713e-02, -1.4291e-02, 1.5903e-03, 0.0),
    10: (16.438, -4.9057e-02, -1.024e-01, 2.0742e-01, -1.4233e-01, 4.8067e-02, -6.7879e-03, 0.0),
    11: (-5.5033, -2.3919e-01, 2.2252e-01, -1.6853e-01, 8.3693e-02, -1.8741e-02, 9.6286e-04, 1.2372e-04),
    12: (-90.0, -2.3389e-01, 1.5051e-01, -6.0543e-02, 1.4788e-02, -1.9617e-03, 1.192e-04, -1.9073e-06),
    13: (-5.8015, -8.0312e-02, 3.5703e-02, -1.0161e-02, 1.6478e-03, -1.5071e-04, 6.3194e-06, -4.3378e-08),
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
