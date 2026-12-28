"""US10598897B2/embodiment-3: miniature camera lens, 6 elements, 3.733 mm, f/2.18. RayOptics
0.9.12.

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
EPD = 3.733 / 2.18
HALF_FIELD = 38.455

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (2.31, 0.25, (1.5352, 56.09)),
    (1.273, 0.03, None),
    (0.982, 0.26, (1.5445, 56)),
    (2.257, 0.221, None),  # 5
    (2.568, 0.23, (1.8052, 25.46)),
    (1.635, 0.121, None),
    (5.276, 0.738, (1.5352, 56.09)),
    (-1.882, 0.739, None),
    (-1.097, 0.29, (1.6713, 19.24)),  # 10
    (-1.552, 0.139, None),
    (2.404, 1.11, (1.7738, 47.17)),
    (1.751, 0.352, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-2.1711, -2.9123e-02, 1.3155e-01, -1.1975e-01, 1.0256e-01, -9.8037e-02, 6.1202e-02, -7.7245e-04),
    3: (-6.218, -3.4118e-01, 3.2061e-01, 1.8404e-01, -5.9279e-01, 9.5328e-02, 5.0287e-01, -3.0599e-01),
    4: (-0.21359, -4.7592e-01, 3.1957e-01, -4.0013e-01, -1.7854e-01, 1.6898e-01, 2.2088e-01, -2.6531e-01),
    5: (2.2279, 2.0304e-01, -3.6708e-01, -1.8744e-02, 6.559e-02, 4.3724e-02, -4.9358e-02, -1.5205e-02),
    6: (-1.3969, -2.7548e-01, 8.5844e-02, 3.7864e-02, 1.5926e-02, -1.4515e-02, -1.2722e-02, -7.1178e-03),
    7: (-1.1847, -3.1584e-01, 1.9922e-01, -5.8711e-02, 3.8574e-03, 3.5955e-03, 4.9464e-03, -6.4468e-03),
    8: (-16.211, -2.1232e-02, -1.0089e-02, 3.8129e-02, -1.1853e-02, -2.9848e-03, 4.0167e-03, -1.3227e-03),
    9: (-0.59738, -2.0258e-02, -3.0832e-03, 1.1368e-02, -1.6851e-03, -5.9337e-04, 1.5982e-03, 1.1978e-03),
    10: (-5.2036, -2.678e-02, 1.5571e-02, 1.3333e-03, -3.3987e-04, 1.14e-04, 4.1719e-05, 0.0),
    11: (-1.5018, 5.3593e-02, -1.3493e-02, 4.765e-03, 8.4256e-04, -5.5788e-05, 1.958e-05, 0.0),
    12: (-19.51, -9.4236e-02, 1.9149e-02, -2.4733e-03, -9.4341e-04, 2.7848e-04, 1.3377e-05, 0.0),
    13: (-6.443, -5.041e-02, 1.4354e-02, -3.1569e-03, 3.6975e-04, -2.0311e-05, 2.5918e-07, 0.0),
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
