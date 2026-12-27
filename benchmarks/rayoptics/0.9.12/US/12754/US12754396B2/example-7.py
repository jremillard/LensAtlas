"""US12754396B2/example-7: wide-angle lens, 18 elements, 24.257 mm, f/2.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 17
EPD = 24.257 / 2.55
HALF_FIELD = 49.4514

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (30.5125, 1.5, (1.8061, 40.7)),  # 1
    (16.2524, 3.8356, None),
    (24.4902, 1.5, (1.55332, 71.7)),
    (16.3786, 9.7096, None),
    (-69.2156, 1.7607, (1.437, 95.1)),  # 5
    (27.3539, 0.01, (1.56732, 42.8)),
    (27.3539, 6.7489, (1.85451, 25.2)),
    (-381.0535, 1.6553, None),
    (-39.6201, 2.9529, (1.92119, 24)),
    (47.9795, 0.3, None),  # 10
    (26.4095, 10.0, (1.81055, 41.1)),
    (-84.4315, 2.5553, None),
    (37.4349, 1.2, (1.6896, 31.1)),
    (18.4764, 0.01, (1.56732, 42.8)),
    (18.4764, 6.6839, (1.55032, 75.5)),  # 15
    (-25.7563, 0.3, None),
    (0.0, 1.2395, None),  # 17: stop
    (120.3554, 2.8421, (1.98612, 16.5)),
    (-77.413, 0.6014, None),
    (-48.6424, 1.1, (1.68948, 31)),  # 20
    (29.3668, 8.6771, None),
    (-133.8294, 3.5039, (1.6935, 53.2)),
    (-33.1144, 0.3, None),
    (308.2462, 6.9443, (1.8042, 46.5)),
    (-27.9059, 0.3, None),  # 25
    (-53.1993, 1.4445, (1.77047, 29.7)),
    (58.8314, 1.7982, None),
    (236.4087, 1.5, (1.85883, 30)),
    (34.1984, 0.01, (1.56732, 42.8)),
    (34.1984, 10.0, (1.497, 81.6)),  # 30
    (-943.3438, 15.8, None),
    (0.0, 1.8, (1.5168, 64.2)),
    (0.0, 1.5, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (0.0, 5.67399e-05, -2.47601e-07, 8.85683e-10, -1.39713e-12, 0.0),
    4: (0.0, 4.85467e-05, -2.63094e-07, -2.02109e-11, 3.89121e-12, -2.08238e-14),
    11: (0.0, 9.36748e-06, 5.17976e-08, 1.08073e-10, 1.99184e-13, -7.63348e-16),
    12: (0.0, 3.68431e-05, 1.86544e-08, 2.0013e-09, -1.46863e-11, 5.98419e-14),
    20: (0.0, 3.90862e-06, -4.65962e-08, 6.186e-10, -3.14226e-12, 0.0),
    21: (0.0, 4.54168e-06, -3.83384e-08, 3.95795e-10, -1.94339e-12, 0.0),
    22: (0.0, 2.95662e-06, 8.18846e-08, -5.1227e-11, -5.58432e-13, -1.18581e-15),
    23: (0.0, 2.25409e-05, 6.39758e-08, 2.29688e-10, -1.40623e-12, 0.0),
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
# From surface 31, the last one with power.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(thickness for _, thickness, _ in ROWS[30:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
