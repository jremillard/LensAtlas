"""US11209620B2/embodiment-1: miniature camera lens, 6 elements, 3.395 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.395 / 2
HALF_FIELD = 41.305

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.757, 0.215, (1.8929, 20.36)),
    (1.4, 0.035, None),
    (1.48, 0.455, (1.713, 53.87)),
    (4.573, 0.181, None),  # 5
    (3.473, 0.221, (1.6613, 20.37)),
    (3.457, 0.214, None),
    (-6.499, 0.498, (1.5352, 56.09)),
    (-2.284, 0.243, None),
    (-0.896, 0.333, (1.6613, 20.37)),  # 10
    (-1.292, 0.035, None),
    (1.518, 0.954, (1.5352, 56.09)),
    (1.385, 0.835, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.55995, -1.105e-01, -3.819e-03, -3.4714e-02, -1.4638e-02, -4.3649e-02, 7.3273e-02, -1.6735e-02),
    3: (-3.7729, -1.6514e-01, 1.5945e-01, -1.1344e-01, -2.9159e-01, 1.4105e-01, 3.9431e-01, -2.865e-01),
    4: (0.89239, -2.399e-01, 3.0926e-01, -1.8608e-01, -1.7053e-01, 1.1112e-01, 1.8102e-01, -1.6871e-01),
    5: (-31.623, -4.228e-02, 4.4711e-02, 7.007e-02, -1.4338e-03, -5.7047e-02, -1.2755e-01, 7.4477e-02),
    6: (-10.641, -2.1534e-01, -3.4088e-02, -3.7327e-02, 1.5231e-01, 9.5756e-02, -1.4064e-01, -3.3909e-02),
    7: (-5.6302, -1.027e-01, -4.1327e-02, 1.1375e-01, 8.8414e-02, -2.3565e-02, -5.0612e-02, 3.2303e-02),
    8: (0.0, -8.2984e-02, 5.4465e-02, 2.2549e-02, 3.4759e-02, 1.9369e-02, -5.5674e-02, -7.3085e-04),
    9: (2.4717, -6.7329e-02, 4.884e-02, 2.4136e-02, 9.9146e-03, 6.8414e-03, 3.047e-03, -7.7866e-03),
    10: (-4.9766, -8.3576e-02, 1.2908e-02, -9.5019e-03, -1.419e-03, 2.1542e-03, 2.0599e-04, 9.5894e-04),
    11: (-3.4781, 1.1106e-02, -2.2984e-02, 3.234e-03, 1.3612e-03, 3.3701e-04, 1.4326e-04, -6.3966e-05),
    12: (-11.033, -9.3291e-02, 1.7272e-02, 2.2097e-05, -1.0869e-04, -6.014e-07, -4.469e-06, 6.3752e-07),
    13: (-5.6291, -4.2317e-02, 8.2991e-03, -1.2535e-03, 7.0052e-05, -1.5528e-06, 1.9359e-07, 9.0279e-10),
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
