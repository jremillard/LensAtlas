"""US8976464B2/example-1: miniature camera lens, 4 elements, 2.22 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.22 / 2.2
HALF_FIELD = 33.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05, None),  # 1: stop
    (1.494, 0.46, (1.5346, 56.16)),
    (-1.8, 0.056, None),
    (-6.835, 0.245, (1.6355, 23.91)),
    (1.844, 0.344, None),  # 5
    (-1.174, 0.452, (1.5346, 56.16)),
    (-0.546, 0.027, None),
    (1.298, 0.355, (1.5346, 56.16)),
    (0.525, 0.25, None),
    (0.0, 0.3, (1.5168, 64.2)),  # 10
    (0.0, 0.603, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (2.915, -1.722e-01, -2.179e-01, -7.109e-01, -3.264e+00, 1.27e+00, 0.0, 0.0),
    3: (-46.79, 2.681e-02, -3.856e+00, 8.818e+00, -7.419e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.11e+00, -9.832e+00, 2.256e+01, -1.399e+01, -3.179e+00, 0.0, 0.0),
    5: (-21.81, 1.173e+00, -6.008e+00, 1.3e+01, -1.325e+01, 5.704e+00, 0.0, 0.0),
    6: (0.9196, 1.389e+00, -1.553e+00, 2.174e+00, -3.533e+00, 3.279e+00, 0.0, 0.0),
    7: (-4.38, -5.917e-01, 2.724e+00, -4.441e+00, 3.866e+00, -1.305e+00, 1.101e-01, 0.0),
    8: (0.0, -7.938e-01, 1.197e+00, -1.688e+00, 1.149e+00, -2.825e-01, 0.0, 0.0),
    9: (-5.69, -3.358e-01, 4.557e-01, -5.128e-01, 2.408e-01, 1.835e-02, -5.966e-02, 1.621e-02),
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
