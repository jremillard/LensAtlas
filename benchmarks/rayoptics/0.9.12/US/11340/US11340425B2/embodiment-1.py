"""US11340425B2/embodiment-1: miniature camera lens, 7 elements, 6.358 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 6.358 / 1.9
HALF_FIELD = 31.645

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.715, 0.611, (1.5439, 55.95)),
    (5.115, 0.122, None),
    (4.194, 0.349, (1.7174, 29.5)),
    (4.44, 0.189, None),  # 5
    (9.991, 0.236, (1.651, 21.51)),
    (4.204, 0.041, None),
    (3.181, 1.149, (1.5439, 55.95)),
    (-107.163, 0.576, None),
    (-9.463, 1.085, (1.6397, 23.53)),  # 10
    (-23.33, 0.263, None),
    (6.575, 1.539, (1.5672, 37.49)),
    (3.668, 0.4, None),
    (-3.867, 0.39, (1.7174, 29.5)),
    (-4.728, 0.001, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.623, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.1456e-03, -2.75e-03, -8.0427e-04, -5.899e-04, -4.1122e-05, 7.0136e-05, -7.7729e-06),
    3: (0.0, -3.0147e-02, -4.3321e-03, 1.2229e-03, -5.0302e-04, 5.6405e-04, -2.5306e-04, 3.4796e-05),
    4: (0.0, -2.5754e-02, -9.0173e-05, 2.7593e-03, 1.225e-03, -4.2826e-04, -5.0198e-05, 1.6376e-05),
    5: (0.0, -1.1476e-02, -4.2218e-03, 7.3031e-04, 2.5986e-04, -1.958e-05, 2.9117e-05, -7.1371e-06),
    6: (0.0, 3.0156e-02, -3.9773e-02, 1.8455e-02, -1.194e-02, 6.3081e-03, -1.5326e-03, 1.3559e-04),
    7: (0.0, 3.6154e-02, -7.194e-02, 5.1484e-02, -2.6069e-02, 1.0094e-02, -2.1723e-03, 1.673e-04),
    8: (0.0, -1.8406e-03, -3.6601e-02, 2.3073e-02, -4.4404e-03, -1.5208e-03, 1.0318e-03, -1.7657e-04),
    9: (0.0, -4.3343e-03, -7.2828e-03, 4.516e-03, -4.5164e-03, 2.2348e-03, -5.1994e-04, 4.3609e-05),
    10: (0.0, -1.3207e-02, 1.2472e-02, -2.3991e-02, 1.8082e-02, -9.1897e-03, 2.5525e-03, -3.0459e-04),
    11: (0.0, -6.418e-02, 5.1902e-02, -2.6172e-02, 7.8989e-03, -1.4948e-03, 1.6406e-04, -7.6518e-06),
    12: (0.0, -1.2238e-01, 6.2952e-02, -2.7566e-02, 8.1576e-03, -1.5909e-03, 1.8189e-04, -8.7537e-06),
    13: (0.0, -7.2823e-02, 2.7441e-02, -6.3935e-03, 8.9847e-04, -7.6955e-05, 3.6766e-06, -7.5145e-08),
    14: (0.0, 3.3615e-02, 3.7455e-04, -1.1735e-03, 2.2652e-04, -2.0951e-05, 9.7891e-07, -1.8338e-08),
    15: (0.0, 5.5182e-02, -1.3589e-02, 1.9622e-03, -1.6008e-04, 6.9459e-06, -1.3093e-07, 3.2459e-10),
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
