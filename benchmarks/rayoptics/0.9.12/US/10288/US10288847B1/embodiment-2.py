"""US10288847B1/embodiment-2: miniature camera lens, 6 elements, 3.82 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.82 / 2.1
HALF_FIELD = 38.275

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (2.2736, 0.23, (1.8052, 25.46)),
    (1.5218, 0.03, None),
    (1.4546, 0.551, (1.5445, 55.99)),
    (-8.3284, 0.581, None),  # 5
    (-10.4949, 0.23, (1.6713, 19.24)),
    (-132.6813, 0.259, None),
    (-1.1709, 0.407, (1.5449, 55.93)),
    (-1.846, 0.03, None),
    (2.3673, 0.761, (1.5352, 56.09)),  # 10
    (-2.5848, 0.602, None),
    (-2.8182, 0.35, (1.5352, 56.09)),
    (2.0523, 0.225, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.2621, -3.1023e-02, -1.6426e-02, -1.8543e-02, -1.0051e-01, 2.1601e-01, -1.8051e-01, 5.8114e-02),
    3: (-9.0567, 5.2055e-03, 4.625e-02, -2.905e-01, 3.6879e-01, -3.1703e-01, 1.7295e-01, -4.0462e-02),
    4: (-9.3097, 1.2477e-01, 3.1457e-02, -1.1026e-01, 1.2234e-01, -5.9847e-02, 3.1589e-02, -1.5531e-02),
    5: (66.41, -2.7569e-02, 3.3801e-02, 2.7468e-02, -2.9917e-02, 2.6134e-01, -3.7486e-01, 1.622e-01),
    6: (98.822, -2.7183e-01, -5.4804e-02, 1.4501e-01, -4.5652e-02, 3.7673e-03, 3.6989e-02, -3.3482e-02),
    7: (-76.33, -1.8017e-01, 2.7279e-02, 1.2334e-04, 1.2094e-02, -7.6207e-04, -1.4211e-03, 3.4595e-03),
    8: (-0.41608, 4.0704e-01, -2.6179e-01, 5.5014e-02, 1.0542e-02, -9.5679e-03, -1.5861e-02, 1.3253e-02),
    9: (-8.8648, -3.7415e-02, -1.2717e-02, 5.4912e-03, -5.4645e-03, -2.0607e-03, 9.3432e-04, 5.0584e-04),
    10: (0.65108, -9.8562e-02, 3.1424e-02, -1.7513e-02, 2.7266e-03, 5.0141e-05, -5.8889e-05, -3.0313e-06),
    11: (0.62266, 8.6333e-02, -3.2216e-02, 4.0282e-03, 3.7922e-04, 2.0849e-05, -8.0094e-07, -7.9753e-07),
    12: (-0.24184, -8.6194e-02, 2.039e-02, 1.4017e-03, -2.2993e-04, -2.575e-05, -2.9089e-06, -5.3957e-07),
    13: (-12.665, -5.3527e-02, 1.257e-02, -1.1738e-03, -3.7089e-05, 2.6704e-06, 2.1332e-06, -2.1053e-07),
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
