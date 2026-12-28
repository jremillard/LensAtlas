"""US11803039B2/table-1: wide-angle lens, 6 elements, 2.289 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 2.289 / 2.04
HALF_FIELD = 60.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.953, None),  # 1: stop
    (-3.293, 0.406, (1.5444, 55.82)),
    (15.905, 0.88, None),
    (2.317, 0.285, (1.6153, 25.94)),
    (4.234, 0.439, None),  # 5
    (4.319, 0.577, (1.5267, 76.6)),
    (-3.264, 0.349, None),
    (14.448, 0.268, (1.67, 19.39)),
    (4.122, 0.207, None),
    (183.512, 1.248, (1.5444, 55.82)),  # 10
    (-0.896, 0.05, None),
    (2.902, 0.506, (1.5876, 29.04)),
    (0.757, 0.738, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.378, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-39.814, 1.1743e-01, -6.4834e-02, 3.028e-02, -1.036e-02, 2.4688e-03, -3.8625e-04, 3.6186e-05, -1.6519e-06, 1.7338e-08),
    3: (41.312, 2.7049e-01, -2.1994e-01, 2.1321e-01, -1.7412e-01, 1.0647e-01, -4.4806e-02, 1.1621e-02, -1.6401e-03, 9.5938e-05),
    4: (-31.182, 2.7131e-01, -7.4177e-01, 1.4133e+00, -2.2806e+00, 2.43e+00, -1.5863e+00, 6.2005e-01, -1.346e-01, 1.2555e-02),
    5: (-7.099, 7.4454e-03, -1.3191e-01, 4.1071e-01, -1.5071e+00, 3.237e+00, -4.0642e+00, 3.1038e+00, -1.3502e+00, 2.6034e-01),
    6: (0.0, 1.3491e-02, -1.2484e-01, 1.0775e+00, -6.3854e+00, 2.2402e+01, -4.8104e+01, 6.1246e+01, -4.2351e+01, 1.2053e+01),
    7: (-7.2712, -1.1364e-01, -9.6717e-03, 1.5691e-01, -8.9707e-01, 1.9942e+00, -2.2693e+00, 8.6719e-01, 4.9679e-01, -4.3578e-01),
    8: (0.0, -2.7309e-01, 2.4022e-01, -7.7505e-01, 1.8396e+00, -3.0974e+00, 3.3459e+00, -2.1565e+00, 7.1503e-01, -8.2723e-02),
    9: (-58.478, -1.0322e-01, -1.2651e-03, 9.8207e-02, -1.9615e-01, 2.2628e-01, -1.5815e-01, 6.6772e-02, -1.573e-02, 1.6013e-03),
    10: (-90.893, -1.6815e-02, -2.2654e-02, 5.5919e-02, -4.6241e-02, 1.8889e-02, -2.6288e-03, -8.2063e-04, 3.414e-04, -3.3505e-05),
    11: (-4.0139, -8.8603e-02, 1.5098e-02, 4.4307e-02, -6.1522e-02, 4.5408e-02, -1.8698e-02, 4.2684e-03, -5.0817e-04, 2.4727e-05),
    12: (-0.26571, -1.7106e-01, 6.0836e-02, -1.5407e-02, 2.9149e-03, -3.8915e-04, 3.3368e-05, -1.6195e-06, 3.3219e-08, 1.5358e-11),
    13: (-4.3576, -7.0786e-02, 2.8004e-02, -8.1758e-03, 1.6434e-03, -2.2331e-04, 1.9833e-05, -1.0893e-06, 3.33e-08, -4.3114e-10),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
