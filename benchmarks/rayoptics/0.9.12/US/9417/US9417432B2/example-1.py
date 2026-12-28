"""US9417432B2/example-1: miniature camera lens, 5 elements, 4.606 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 4.606 / 2.22
HALF_FIELD = 40.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.27, None),  # 1: stop
    (2.0, 0.7, (1.5438, 55.57)),
    (-19.415, 0.039, None),
    (8.583, 0.2, (1.6349, 23.97)),
    (2.352, 0.436, None),  # 5
    (11.465, 0.664, (1.5348, 55.66)),
    (24.906, 0.489, None),
    (-9.05, 0.711, (1.5348, 55.66)),
    (-1.43, 0.44, None),
    (-17.139, 0.554, (1.5348, 55.66)),  # 10
    (1.561, 0.347, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.854, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.1839, 2.229e-03, -2.415e-02, 3.548e-02, -3.765e-02, 1.902e-02, -6.82e-03),
    3: (0.0, -1.094e-01, 3.805e-01, -5.449e-01, 3.484e-01, -1.1e-01, 1.434e-02),
    4: (0.0, -2.342e-01, 6.868e-01, -9.523e-01, 6.738e-01, -2.47e-01, 4.078e-02),
    5: (-7.594, -8.591e-02, 3.318e-01, -4.117e-01, 2.795e-01, -9.261e-02, 1.247e-02),
    6: (0.0, -8.517e-02, 2.182e-02, -2.443e-03, -7.379e-03, 6.524e-03, 0.0),
    7: (0.0, -5.156e-02, -1.586e-02, 1.093e-02, -7.391e-03, 2.645e-03, 0.0),
    8: (0.0, 1.95e-02, -3.241e-03, -5.452e-03, 1.946e-03, -2.215e-04, 0.0),
    9: (-1.995, 6.957e-02, -4.168e-02, 2.57e-02, -7.904e-03, 1.131e-03, -6.213e-05),
    10: (0.0, -4.731e-02, 5.263e-05, 4.243e-03, -9.383e-04, 8.324e-05, -2.747e-06),
    11: (-6.564, -4.413e-02, 1.101e-02, -2.123e-03, 2.581e-04, -1.827e-05, 5.651e-07),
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
