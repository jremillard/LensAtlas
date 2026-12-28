"""US11480771B2/embodiment-1: miniature camera lens, 6 elements, 5.42 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.42 / 1.9
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.643, None),  # 1: stop
    (1.856, 0.873, (1.545, 55.81)),
    (8.352, 0.108, None),
    (14.116, 0.27, (1.67, 19.39)),
    (4.195, 0.369, None),  # 5
    (12.616, 0.403, (1.5843, 28.25)),
    (16.314, 0.331, None),
    (16.867, 0.32, (1.6153, 25.94)),
    (14.744, 0.545, None),
    (5.486, 0.652, (1.545, 55.81)),  # 10
    (-6.064, 0.48, None),
    (-6.868, 0.48, (1.545, 55.81)),
    (2.754, 0.15, None),
    (0.0, 0.21, (1.5168, 64.21)),
    (0.0, 0.799, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.38521, -1.8073e-02, 1.2813e-01, -3.3265e-01, 5.3796e-01, -5.5141e-01, 3.6018e-01, -1.4525e-01, 3.2972e-02, -3.2354e-03),
    3: (-0.6119, -4.8532e-02, 6.4347e-02, -6.3357e-02, 3.2826e-02, 7.4876e-03, -2.4095e-02, 1.5429e-02, -4.4093e-03, 4.7503e-04),
    4: (69.604, -8.553e-02, 2.023e-01, -3.992e-01, 6.5839e-01, -7.6479e-01, 5.8679e-01, -2.8144e-01, 7.6422e-02, -8.9597e-03),
    5: (2.968, -9.3033e-02, 5.3479e-01, -1.9864e+00, 4.9589e+00, -7.8838e+00, 7.9416e+00, -4.905e+00, 1.695e+00, -2.5059e-01),
    6: (-141.38, -5.3937e-02, -3.0002e-02, 2.3965e-01, -6.8988e-01, 1.057e+00, -9.8025e-01, 5.5158e-01, -1.7573e-01, 2.4737e-02),
    7: (-98.441, -9.6983e-02, 1.903e-01, -5.5666e-01, 1.0744e+00, -1.3525e+00, 1.0644e+00, -5.03e-01, 1.295e-01, -1.3782e-02),
    8: (-101.55, -1.2336e-01, -1.0544e-03, 1.8498e-01, -3.3659e-01, 3.2494e-01, -1.9505e-01, 7.2362e-02, -1.5294e-02, 1.4151e-03),
    9: (43.412, -1.3392e-01, 3.9328e-02, 3.5174e-02, -6.0413e-02, 4.3276e-02, -1.7395e-02, 4.0192e-03, -4.9861e-04, 2.573e-05),
    10: (1.8429, -1.0648e-02, -3.608e-02, 2.7233e-02, -1.4054e-02, 4.3885e-03, -7.9632e-04, 8.3104e-05, -4.6557e-06, 1.0889e-07),
    11: (-4.2876, 5.989e-02, -5.3871e-02, 2.8101e-02, -1.081e-02, 2.7551e-03, -4.3433e-04, 4.0543e-05, -2.0525e-06, 4.3416e-08),
    12: (-0.99944, -9.5577e-02, 3.4833e-02, -6.56e-03, 9.1673e-04, -1.0629e-04, 9.5661e-06, -5.835e-07, 2.0723e-08, -3.2071e-10),
    13: (-15.131, -6.2447e-02, 2.2302e-02, -6.0322e-03, 1.1506e-03, -1.4693e-04, 1.1836e-05, -5.6287e-07, 1.4173e-08, -1.4286e-10),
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
