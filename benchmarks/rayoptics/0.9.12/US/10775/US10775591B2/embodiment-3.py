"""US10775591B2/embodiment-3: miniature camera lens, 6 elements, 4.338 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 4.338 / 2.1
HALF_FIELD = 38.99

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.224, None),  # 1: stop
    (2.174, 0.266, (1.628, 38)),
    (3.213, 0.05, None),
    (3.806, 0.643, (1.4739, 55.9)),
    (15.102, 0.103, None),  # 5
    (9.85, 0.248, (1.5762, 23.5)),
    (5.701, 0.401, None),
    (10.36, 0.326, (2.0978, 55.8)),
    (-13.941, 0.492, None),
    (-2.261, 0.326, (2.0994, 21.4)),  # 10
    (-2.834, 0.887, None),
    (2.49, 0.719, (1.6797, 55.7)),
    (1.314718, 0.492, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.188, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (1.1288, -8.506335e-03, -6.51483e-03, -9.200365e-03, 6.145246e-03, -8.140678e-03, 4.232052e-03, -2.693159e-03),
    3: (6.2427, -4.70061e-04, -3.3230587e-02, 3.8357493e-02, 1.1538845e-02, -9.606951e-03, 1.26792e-04, -1.1326399e-02),
    4: (4.2841, 1.2082198e-02, -2.3753751e-02, 2.4294915e-02, 4.6153404e-02, -2.5495455e-02, -4.232856e-03, -1.583495e-03),
    5: (-28.227, -7.5143844e-02, 1.3004527e-02, -1.2600217e-01, 7.4409901e-02, 2.4191536e-02, -8.85307e-03, -2.592673e-03),
    6: (18.157, -1.2950266e-01, 5.504332e-03, -3.5507517e-02, -2.3923586e-02, 8.7500567e-02, -3.1920635e-02, 6.97478e-04),
    7: (-78.699, -3.2517676e-02, 3.9772605e-02, -1.5066102e-01, 1.8601392e-01, -1.1899347e-01, 3.5676443e-02, -2.475299e-03),
    8: (61.585, 2.8391293e-02, -3.7189236e-02, 6.8255863e-02, -5.9447381e-02, -5.168457e-03, 2.5107034e-02, -9.997536e-03),
    9: (-822.98, 5.749497e-02, -6.0697109e-02, 1.1964689e-01, -1.0575996e-01, 3.794662e-02, -6.979788e-03, 8.26189e-04),
    10: (-1.633, 2.0072453e-01, -2.8077264e-01, 3.8689094e-01, -4.354756e-01, 3.0696947e-01, -1.1612085e-01, 1.73527e-02),
    11: (-38.004, -7.5572845e-02, 2.0925141e-01, -2.6043941e-01, 1.7379708e-01, -6.5514086e-02, 1.27e-02, -9.67e-04),
    12: (-0.85725, -7.5572845e-02, 2.9161077e-02, -3.476363e-03, -1.73989e-05, 3.36e-05, 8.79e-07, -3.19e-07),
    13: (-3.2931, -1.287904e-01, 1.6441515e-02, -2.740893e-03, 1.76619e-04, 2.93e-06, -5.76e-07, 4.91e-09),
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
