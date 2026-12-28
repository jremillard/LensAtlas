"""US11333853B2/embodiment-1: miniature camera lens, 6 elements, 4.307 mm, f/1.75. RayOptics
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
EPD = 4.307 / 1.75
HALF_FIELD = 42.46

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.475, None),  # 1: stop
    (2.086, 0.731, (1.5467, 55.82)),
    (4.454, 0.481, None),
    (-7.327, 0.368, (1.6781, 19.39)),
    (-38.733, 0.09, None),  # 5
    (-23.611, 0.577, (1.5467, 55.82)),
    (-1.501, 0.224, None),
    (-1.75, 0.159, (1.6516, 22.54)),
    (-7.577, 0.488, None),
    (2.456, 0.67, (1.6464, 23.54)),  # 10
    (10.059, 0.964, None),
    (-6.507, 0.252, (1.5467, 55.82)),
    (2.451, 0.338, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.15, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.53599, 3.0931e-02, -1.8473e-02, -2.3863e-02, 7.1658e-02, -6.3792e-02, 2.8909e-02, -7.6416e-03, 2.0554e-03, -3.7294e-04),
    3: (8.946, -2.9874e-02, 9.3589e-02, -1.9439e-01, 3.3679e-01, -3.8594e-01, 2.6678e-01, -1.1153e-01, 2.8346e-02, -2.3099e-03),
    4: (33.296, -9.0745e-02, 1.0996e-01, -3.3749e-01, 7.4795e-01, -1.0956e+00, 9.9135e-01, -5.2423e-01, 1.5269e-01, -1.9064e-02),
    5: (-1000.0, -3.3509e-02, 4.775e-03, -2.5167e-01, 7.7288e-01, -1.2198e+00, 1.1489e+00, -6.4036e-01, 1.8883e-01, -2.0788e-02),
    6: (-71.338, -3.6905e-02, 1.4877e-02, 2.8038e-01, -9.8115e-01, 1.7773e+00, -1.9797e+00, 1.3336e+00, -4.9859e-01, 7.9391e-02),
    7: (-8.2763, -1.2496e-01, 1.8977e-01, -5.2835e-02, -3.269e-01, 7.0552e-01, -7.1001e-01, 3.9214e-01, -1.1547e-01, 1.4211e-02),
    8: (-11.386, -8.3459e-02, 1.8489e-01, -2.0958e-01, 1.7753e-01, -1.1879e-01, 6.3197e-02, -2.3895e-02, 5.3594e-03, -5.2073e-04),
    9: (-26.438, -7.7851e-02, 3.8206e-02, 2.0164e-02, -4.6674e-02, 3.414e-02, -1.2324e-02, 2.3115e-03, -1.8482e-04, -1.837e-06),
    10: (-20.243, 4.5648e-02, -8.8532e-02, 8.6995e-02, -6.167e-02, 2.826e-02, -8.1865e-03, 1.4282e-03, -1.3537e-04, 5.1457e-06),
    11: (-84.948, 3.8593e-02, -5.3401e-02, 4.1114e-02, -2.2919e-02, 8.4304e-03, -1.9869e-03, 2.8869e-04, -2.359e-05, 8.3035e-07),
    12: (1.196, -1.0416e-01, 3.186e-02, -6.6921e-03, 2.0699e-03, -5.5666e-04, 8.9573e-05, -8.1354e-06, 3.9137e-07, -7.8678e-09),
    13: (-15.475, -7.326e-02, 2.8272e-02, -9.3123e-03, 2.3298e-03, -4.0713e-04, 4.6803e-05, -3.3363e-06, 1.3279e-07, -2.2323e-09),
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
