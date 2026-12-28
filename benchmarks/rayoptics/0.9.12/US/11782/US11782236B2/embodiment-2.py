"""US11782236B2/embodiment-2: wide-angle lens, 6 elements, 3.464 mm, f/1.74. RayOptics 0.9.12.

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
EPD = 3.464 / 1.74
HALF_FIELD = 48.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.073, None),  # 1: stop
    (-5.661, 0.23, (1.5444, 55.82)),
    (-8.199, 0.66, None),
    (2.446, 0.478, (1.5444, 55.82)),
    (32.411, 0.464, None),  # 5
    (-12.42, 0.517, (1.5444, 55.82)),
    (-3.242, 0.063, None),
    (-10.381, 0.399, (1.661, 20.53)),
    (5.943, 0.133, None),
    (-14.969, 1.671, (1.5444, 55.23)),  # 10
    (-0.749, 0.033, None),
    (9.294, 0.526, (1.5385, 56.11)),
    (0.666, 0.76, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.454, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-32.079, 9.5206e-02, -3.2156e-02, 1.8834e-02, -7.2032e-03, 9.5447e-04, 5.4723e-04, -2.5407e-04, 3.2453e-05, -6.7245e-07),
    3: (-79.579, 1.2956e-01, -6.2448e-02, 1.0776e-01, -1.5792e-01, 1.7707e-01, -1.3327e-01, 6.3782e-02, -1.733e-02, 2.035e-03),
    4: (-1.4459, 3.8152e-02, -1.4701e-02, 2.599e-02, 5.7083e-02, -3.2796e-01, 6.2865e-01, -6.1704e-01, 3.1208e-01, -6.4438e-02),
    5: (99.0, -1.3164e-02, 3.0408e-03, -3.7601e-02, 1.2748e-01, -2.5616e-01, 3.2937e-01, -2.6405e-01, 1.2096e-01, -2.3779e-02),
    6: (75.419, -2.4112e-02, 1.9872e-02, -3.3039e-01, 9.5295e-01, -1.4936e+00, 1.2914e+00, -5.662e-01, 6.8939e-02, 1.6684e-02),
    7: (3.1781, -1.2923e-02, -1.0027e-01, -5.2127e-01, 1.7213e+00, -2.2759e+00, 1.5727e+00, -5.5576e-01, 7.175e-02, 3.7222e-03),
    8: (31.855, -1.1266e-01, 1.0938e-01, -1.1319e+00, 2.5931e+00, -2.9177e+00, 1.7897e+00, -5.677e-01, 7.266e-02, 0.0),
    9: (-28.273, -1.3205e-01, 3.1879e-01, -7.6168e-01, 1.0219e+00, -8.4886e-01, 4.5182e-01, -1.4856e-01, 2.719e-02, -2.0922e-03),
    10: (-21.983, -1.0739e-01, 2.3689e-01, -3.3166e-01, 2.0695e-01, -2.9874e-02, -2.6509e-02, 1.4352e-02, -2.8043e-03, 2.0147e-04),
    11: (-4.1867, -1.4985e-01, 1.5898e-01, -1.5483e-01, 1.1015e-01, -5.4341e-02, 1.8107e-02, -3.7567e-03, 4.2885e-04, -2.0415e-05),
    12: (-92.543, -5.4612e-02, 1.916e-02, -1.8087e-02, 1.1816e-02, -4.3793e-03, 9.5876e-04, -1.2262e-04, 8.4656e-06, -2.4399e-07),
    13: (-4.6332, -3.2794e-02, 8.1891e-03, -2.1642e-03, 5.4584e-04, -1.0891e-04, 1.4482e-05, -1.1801e-06, 5.3288e-08, -1.0216e-09),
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
