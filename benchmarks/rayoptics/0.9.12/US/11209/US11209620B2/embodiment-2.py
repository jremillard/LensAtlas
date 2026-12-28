"""US11209620B2/embodiment-2: miniature camera lens, 6 elements, 3.402 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.402 / 2
HALF_FIELD = 41.115

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.789, 0.215, (1.9229, 18.9)),
    (1.439, 0.035, None),
    (1.516, 0.462, (1.741, 52.64)),
    (4.486, 0.177, None),  # 5
    (3.446, 0.219, (1.6613, 20.37)),
    (3.403, 0.225, None),
    (-6.548, 0.521, (1.5352, 56.09)),
    (-2.286, 0.244, None),
    (-0.883, 0.346, (1.6613, 20.37)),  # 10
    (-1.309, 0.035, None),
    (1.42, 0.91, (1.5352, 56.09)),
    (1.34, 0.836, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.50393, -1.1125e-01, -1.197e-04, -3.1791e-02, -1.1365e-02, -4.1632e-02, 7.4732e-02, -2.4748e-02),
    3: (-3.8809, -1.6231e-01, 1.6927e-01, -1.0352e-01, -2.8535e-01, 1.3093e-01, 3.6942e-01, -2.6618e-01),
    4: (0.97019, -2.2815e-01, 3.1207e-01, -1.8453e-01, -1.7462e-01, 1.0855e-01, 1.8468e-01, -1.624e-01),
    5: (-28.757, -4.014e-02, 4.5539e-02, 5.8245e-02, -3.2012e-02, -6.4801e-02, -9.13e-02, 9.3121e-02),
    6: (-8.7996, -2.1248e-01, -3.0596e-02, -4.6194e-02, 1.2698e-01, 4.9998e-02, -1.8593e-01, 1.0121e-01),
    7: (-4.552, -1.0035e-01, -3.9183e-02, 1.1664e-01, 8.4152e-02, -3.992e-02, -6.4078e-02, 6.5364e-02),
    8: (0.0, -9.0635e-02, 5.3694e-02, 2.7621e-02, 4.2382e-02, 1.6477e-02, -6.7719e-02, 1.0794e-03),
    9: (2.4093, -6.7786e-02, 5.1064e-02, 2.5475e-02, 9.0023e-03, 5.2514e-03, 2.7544e-03, -7.5428e-03),
    10: (-5.0432, -7.9476e-02, 1.2145e-02, -8.9327e-03, 6.0387e-04, 2.7884e-03, -1.5861e-04, -3.0612e-04),
    11: (-3.7335, 9.8247e-03, -2.3057e-02, 3.3338e-03, 1.4114e-03, 3.5869e-04, 1.4399e-04, -8.5483e-05),
    12: (-9.695, -9.3259e-02, 1.708e-02, -7.1648e-06, -1.1123e-04, 4.3628e-07, -4.2986e-06, 6.2563e-07),
    13: (-5.5718, -4.3942e-02, 8.5026e-03, -1.2722e-03, 6.8894e-05, -1.6943e-06, 1.928e-07, 3.7769e-09),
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
