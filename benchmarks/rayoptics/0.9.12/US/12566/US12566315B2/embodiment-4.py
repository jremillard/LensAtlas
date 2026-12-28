"""US12566315B2/embodiment-4: telephoto lens, 4 elements, 11.701 mm, f/3.44. RayOptics 0.9.12.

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
EPD = 11.701 / 3.44
HALF_FIELD = 9.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.526, None),  # 1: stop
    (2.915, 1.7, (1.5444, 55.82)),
    (-29.117, 0.109, None),
    (-64.466, 0.43, (1.64, 23.54)),
    (3.785, 1.882, None),  # 5
    (10.702, 0.42, (1.5444, 55.82)),
    (5.739, 0.05, None),
    (3.407, 1.159, (1.661, 20.53)),
    (4.148, 4.011, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 1.08, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.86629, -4.0252e-03, -4.021e-03, 6.3019e-03, -5.5064e-03, 2.4055e-03, -4.7397e-04, -1.2078e-05, 2.0115e-05, -2.3523e-06),
    3: (-200.0, 4.2276e-02, -1.5231e-01, 3.7212e-01, -4.9249e-01, 3.8358e-01, -1.8195e-01, 5.1703e-02, -8.0655e-03, 5.2605e-04),
    4: (200.04, 2.9384e-02, -1.4687e-01, 3.7569e-01, -5.1904e-01, 4.2335e-01, -2.1039e-01, 6.2649e-02, -1.0247e-02, 7.014e-04),
    5: (-14.578, 2.6954e-02, -5.3088e-02, 1.354e-01, -2.2759e-01, 2.3823e-01, -1.5378e-01, 5.9591e-02, -1.2643e-02, 1.1136e-03),
    6: (-186.75, 6.6438e-02, -1.4436e-01, 3.8228e-01, -7.8694e-01, 1.1164e+00, -1.0299e+00, 5.8347e-01, -1.8369e-01, 2.4571e-02),
    7: (15.74, 7.9002e-02, -5.1426e-01, 1.7254e+00, -3.5999e+00, 4.973e+00, -4.4668e+00, 2.4729e+00, -7.6115e-01, 9.9194e-02),
    8: (0.65999, 1.3859e-02, -3.6572e-01, 1.3305e+00, -2.8453e+00, 3.9437e+00, -3.5115e+00, 1.9169e+00, -5.8028e-01, 7.4289e-02),
    9: (-56.971, 7.6119e-02, -1.6564e-01, 3.2367e-01, -5.1591e-01, 5.8613e-01, -4.4451e-01, 2.1166e-01, -5.6872e-02, 6.5477e-03),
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
