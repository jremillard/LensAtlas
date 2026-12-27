"""US9110271B2/example-4: miniature camera lens, 7 elements, 6.91 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.91 / 2.4
HALF_FIELD = 40.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (3.909, 0.727, (1.5438, 55.57)),
    (500.0, 0.053, None),
    (4.925, 0.45, (1.6349, 23.97)),
    (3.448, 0.603, None),  # 5
    (-57.008, 1.105, (1.5438, 55.57)),
    (-5.0, 0.317, None),
    (-5.137, 0.6, (1.6349, 23.97)),
    (113.766, 0.173, None),
    (-5.583, 1.255, (1.5346, 56.16)),  # 10
    (-2.301, 0.053, None),
    (6.823, 0.737, (1.6349, 23.97)),
    (6.696, 1.028, None),
    (44.7468, 1.0, (1.5346, 56.16)),
    (3.2663, 0.8, None),  # 15
    (0.0, 0.3, (1.564, 51.3)),
    (0.0, 0.422, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 2.504e-03, -6.007e-04, 5.905e-04, -1.954e-04, 0.0, 0.0, 0.0),
    3: (0.0, 4.631e-03, 1.143e-03, -1.217e-03, 2.229e-05, 0.0, 0.0, 0.0),
    4: (0.0, -1.322e-02, 4.807e-03, -2.279e-03, 1.741e-04, 0.0, 0.0, 0.0),
    5: (0.0, -2.172e-02, 4.213e-03, -1.538e-03, 1.088e-04, 0.0, 0.0, 0.0),
    6: (0.0, -8.638e-03, -1.861e-03, -2.196e-04, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -2.794e-03, -2.571e-03, -3.078e-04, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -1.772e-02, -3.861e-04, -4.941e-04, 3.213e-05, 0.0, 0.0, 0.0),
    9: (0.0, -1.741e-02, 1.286e-03, -1.585e-04, 2.416e-05, 0.0, 0.0, 0.0),
    10: (0.0, -1.542e-04, 1.571e-03, -4.206e-05, -4.702e-06, 0.0, 0.0, 0.0),
    11: (-2.803, -1.114e-02, 1.826e-03, 1.158e-04, -1.314e-05, -8.268e-07, 6.918e-08, 0.0),
    12: (0.0, -1.283e-03, -5.2e-04, 2.243e-05, -2.367e-06, 1.112e-07, 0.0, 0.0),
    13: (0.0, -3.696e-03, -2.537e-04, 5.157e-06, -1.905e-07, 2.684e-08, -5.278e-10, 0.0),
    14: (0.0, -1.326e-02, 5.94e-04, 7.406e-06, -9.038e-07, 1.326e-08, 1.455e-10, -3.43e-12),
    15: (-6.299, -8.438e-03, 5.314e-04, -2.122e-05, 4.927e-07, -7.646e-09, 7.431e-11, 0.0),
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
