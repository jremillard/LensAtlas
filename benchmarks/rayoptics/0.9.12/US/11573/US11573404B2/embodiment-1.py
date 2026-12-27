"""US11573404B2/embodiment-1: miniature camera lens, 6 elements, 5.477 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.477 / 1.9
HALF_FIELD = 39.305

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.598, None),  # 1: stop
    (1.936, 0.885, (1.5444, 55.82)),
    (7.737, 0.104, None),
    (5.669, 0.25, (1.67, 19.39)),
    (3.239, 0.458, None),  # 5
    (17.287, 0.4, (1.6153, 25.94)),
    (14.285, 0.157, None),
    (-49.797, 0.4, (1.6359, 23.82)),
    (-46.351, 0.281, None),
    (-19.484, 0.799, (1.5444, 55.82)),  # 10
    (-4.452, 0.598, None),
    (4.231, 0.929, (1.5346, 55.69)),
    (1.787, 0.6, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.396, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.79253, 5.8493e-03, 5.0971e-02, -1.2919e-01, 1.9592e-01, -1.8109e-01, 1.0456e-01, -3.7101e-02, 7.4587e-03, -6.6087e-04),
    3: (0.0, -7.0582e-02, 1.3747e-01, -2.5912e-01, 3.7999e-01, -3.7722e-01, 2.3979e-01, -9.321e-02, 2.0132e-02, -1.8571e-03),
    4: (0.0, -9.3932e-02, 1.707e-01, -2.7812e-01, 4.576e-01, -5.3934e-01, 4.0755e-01, -1.8648e-01, 4.7238e-02, -5.1272e-03),
    5: (0.0, -4.312e-02, 1.3121e-01, -2.9745e-01, 6.7424e-01, -9.6965e-01, 8.68e-01, -4.7738e-01, 1.5328e-01, -2.2409e-02),
    6: (0.0, -7.5177e-02, 1.0675e-01, -3.0858e-01, 5.9158e-01, -7.4681e-01, 5.9707e-01, -2.8699e-01, 7.5834e-02, -8.3589e-03),
    7: (0.0, -1.1736e-01, 1.3122e-01, -2.858e-01, 4.1088e-01, -3.7731e-01, 2.1665e-01, -6.9046e-02, 9.6681e-03, -2.0305e-04),
    8: (0.0, -1.284e-01, 1.4038e-01, -2.5325e-01, 3.3459e-01, -2.8739e-01, 1.7027e-01, -6.5761e-02, 1.4423e-02, -1.3432e-03),
    9: (0.0, -9.2148e-02, 1.1766e-01, -1.5723e-01, 1.4938e-01, -8.8852e-02, 3.373e-02, -8.056e-03, 1.1037e-03, -6.597e-05),
    10: (0.0, -5.5192e-02, 8.7555e-02, -9.725e-02, 6.5468e-02, -2.9251e-02, 8.8443e-03, -1.7183e-03, 1.9126e-04, -9.2034e-06),
    11: (0.0, -5.3647e-02, 6.6256e-02, -4.1374e-02, 1.5785e-02, -4.1341e-03, 8.0847e-04, -1.1661e-04, 1.0715e-05, -4.4584e-07),
    12: (0.0, -1.5013e-01, 7.5675e-02, -2.8939e-02, 7.498e-03, -1.2581e-03, 1.3455e-04, -8.8602e-06, 3.2766e-07, -5.2129e-09),
    13: (-6.336, -3.9109e-02, 1.3852e-02, -3.6246e-03, 6.4296e-04, -7.8192e-05, 6.401e-06, -3.3537e-07, 1.0101e-08, -1.3229e-10),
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
