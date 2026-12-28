"""US9134506B2/example-3: miniature camera lens, 5 elements, 3.19 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3.19 / 2.5
HALF_FIELD = 42.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.186, 0.44, (1.544, 55.6)),
    (-10.62, 0.03, None),
    (-4.854, 0.25, (1.638, 23.3)),
    (4.589, 0.214, None),  # 5
    (6.439, 0.372, (1.535, 56.1)),
    (5.148, 0.259, None),
    (-3.178, 0.383, (1.544, 55.6)),
    (-0.997, 0.438, None),
    (-3.606, 0.258, (1.525, 56)),  # 10
    (1.294, 0.2, None),
    (0.0, 0.1, (1.517, 64.2)),
    (0.0, 0.566, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.9967, 1.679e-02, -1.404e-01, 9.485e-02, -1.274e+00, 0.0, 0.0, 0.0),
    3: (0.0, -8.358e-02, -1.719e-01, 1.5e-02, -1.034e+00, 1.251e+00, 0.0, 0.0),
    4: (0.0, 2.357e-01, 2.274e-01, -2.298e-01, -1.029e+00, 3.089e+00, 0.0, 0.0),
    5: (0.0, 2.833e-01, 4.201e-01, -4.506e-01, 2.221e-01, 2.297e+00, -1.953e+00, 0.0),
    6: (0.0, -3.164e-01, 1.427e-01, 2.082e-01, -3.453e-01, -2.159e-01, 4.198e-02, 1.585e+00),
    7: (0.9156, -1.971e-01, -8.343e-02, 6.876e-02, -1.074e-01, 6.711e-02, 8.789e-02, -6.472e-02),
    8: (-17.13, 1.202e-01, -1.585e-01, -9.346e-02, 4.79e-02, -2.388e-02, 6.872e-03, 0.0),
    9: (-4.159, 3.945e-03, 1.515e-01, -1.821e-01, 8.369e-02, -1.243e-02, -4.632e-04, 0.0),
    10: (0.0, -2.247e-01, 7.433e-02, 7.767e-04, 2.755e-04, -3.037e-04, -1.001e-04, 0.0),
    11: (-11.88, -1.773e-01, 8.498e-02, -2.959e-02, 4.848e-03, -3.135e-04, 2.946e-05, -1.315e-05),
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
