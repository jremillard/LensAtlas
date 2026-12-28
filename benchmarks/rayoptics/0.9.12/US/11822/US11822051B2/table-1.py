"""US11822051B2/table-1: camera lens, 7 elements, 14 mm, f/2.9. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 8
EPD = 14 / 2.9
HALF_FIELD = 16.31

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 2.75, (1.6349, 23.9)),  # 1
    (0.0, 2.75, (1.6349, 23.9)),
    (0.0, 1.45, None),
    (13.11983, 2.4, (1.66, 20.4)),
    (55.33719, 1.4, None),  # 5
    (79.22416, 1.0, (1.5676, 37.3)),
    (4.56186, 0.0, None),
    (0.0, 4.98204, None),  # 8: stop
    (5.0006, 2.0396, (1.5441, 56)),
    (-14.54475, 0.2797, None),  # 10
    (-33.94623, 1.0856, (1.615, 25.9)),
    (6.74849, 0.15, None),
    (6.52421, 1.2, (1.5441, 56)),
    (-34.1557, 4.22285, None),
    (-10.78105, 3.38, (1.6714, 19.2)),  # 15
    (-6.83464, 0.428, None),
    (-18.68595, 1.1363, (1.5441, 56)),
    (8.96586, 3.0, None),
    (0.0, 0.3, (1.5167, 64.1)),
    (0.0, 0.6958, None),  # 20
    (0.0, 0.1209, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    4: (-17.20801686, 1.700732e-03, -4.33e-05, -1.34e-05, 5.91e-06, -1.24e-06, 1.53e-07, -1.14e-08, 4.66e-10, -8.14e-12),
    5: (-99.0, 1.691681e-03, -1.50474e-04, -2.43e-05, 2.48e-05, -8.68e-06, 1.68e-06, -1.89e-07, 1.17e-08, -3.04e-10),
    6: (0.0, -6.863742e-03, 7.25e-05, 2.19949e-04, -8.05e-05, 1.58e-05, -1.8e-06, 9.51e-08, 6.24e-10, -2.05e-10),
    7: (0.0, -1.0489527e-02, 4.69437e-04, 2.45287e-04, -1.32566e-04, 3.69e-05, -6.55e-06, 7.31e-07, -4.64e-08, 1.27e-09),
    9: (0.0, -3.28224e-04, -7.12e-05, 1.0861e-04, -4.54e-05, 1e-05, -1.29e-06, 9.89e-08, -4.31e-09, 8.14e-11),
    10: (0.0, -3.732084e-03, 3.523602e-03, -1.153936e-03, 1.8246e-04, -1.45e-05, 1.06e-06, -1.61e-07, 1.5e-08, -4.9e-10),
    11: (0.0, -9.135281e-03, 7.41662e-03, -3.226869e-03, 8.81436e-04, -1.745e-04, 2.64e-05, -2.81e-06, 1.77e-07, -4.77e-09),
    12: (0.0, -2.0725944e-02, 2.2153087e-02, -1.3695274e-02, 5.451772e-03, -1.435453e-03, 2.47054e-04, -2.65e-05, 1.59e-06, -4.08e-08),
    13: (0.0, -1.5427782e-02, 2.0174888e-02, -1.2722338e-02, 5.098508e-03, -1.325182e-03, 2.21292e-04, -2.27e-05, 1.3e-06, -3.17e-08),
    14: (0.0, 2.943557e-03, 1.383243e-03, -8.24749e-04, 2.85009e-04, -3.77e-05, -4.93e-06, 2.33e-06, -2.87e-07, 1.22e-08),
    15: (0.0, 2.081062e-03, -2.61606e-04, 1.18719e-04, -7.62e-05, 2.4e-05, -4.45e-06, 4.86e-07, -2.93e-08, 7.47e-10),
    16: (0.0, -7.427565e-03, 3.771083e-03, -8.68256e-04, 1.00431e-04, -3.22e-06, -6.17e-07, 8.51e-08, -4.35e-09, 8.31e-11),
    17: (0.0, -3.1134906e-02, 9.448114e-03, -1.715307e-03, 1.03008e-04, 2.4e-05, -6.09e-06, 6.1e-07, -3.03e-08, 6.1e-10),
    18: (0.0, -2.1012308e-02, 5.710653e-03, -1.332883e-03, 2.43879e-04, -3.37e-05, 3.41e-06, -2.37e-07, 9.95e-09, -1.87e-10),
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
# From surface 18, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[17:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
