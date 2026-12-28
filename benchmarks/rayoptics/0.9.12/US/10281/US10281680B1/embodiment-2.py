"""US10281680B1/embodiment-2: miniature camera lens, 6 elements, 4.432 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.432 / 2.2
HALF_FIELD = 41.415

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25, None),  # 1: stop
    (1.72, 0.569, (1.5439, 55.95)),
    (18.139, 0.06, None),
    (8.359, 0.265, (1.6448, 22.44)),
    (3.097, 0.508, None),  # 5
    (-19.56, 0.294, (1.713, 53.87)),
    (-6.181, 0.372, None),
    (-3.925, 0.363, (1.6355, 23.97)),
    (-11.212, 0.326, None),
    (3.617, 0.65, (1.741, 52.64)),  # 10
    (-16.713, 0.654, None),
    (-1.357, 0.362, (1.5352, 56.12)),
    (-9.43, 0.35, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.203, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.26796, 4.3925e-03, 3.4023e-03, -2.9755e-02, 1.3396e-04, 6.165e-03, 1.8804e-02, -2.5052e-02),
    3: (172.0, -1.1261e-01, 1.1677e-01, -4.2998e-02, -5.1838e-02, 6.1149e-03, 1.6459e-02, -7.3753e-03),
    4: (44.937, -1.4244e-01, 2.0478e-01, -6.2466e-02, -4.572e-02, -6.2512e-03, 1.6761e-02, 4.5616e-03),
    5: (4.8057, -5.9279e-02, 9.9941e-02, -2.2536e-02, 4.1848e-03, -4.2393e-02, 4.208e-02, -1.2006e-02),
    6: (0.0, -1.0735e-01, -2.1917e-02, -8.2201e-03, -1.812e-02, 5.0296e-02, 3.8681e-03, -9.0548e-03),
    7: (-13.752, -8.9141e-02, -3.6656e-02, 1.0084e-02, 1.9426e-02, -9.9389e-03, 4.9408e-03, 1.7754e-03),
    8: (-43.77, -1.0875e-01, 7.4749e-02, -1.2219e-02, -1.2363e-03, 1.529e-03, -1.4672e-03, 3.1836e-04),
    9: (-4.7905, -1.1394e-01, 6.1656e-02, -2.18e-03, -2.3119e-03, -3.1168e-04, 1.2883e-04, 1.9177e-06),
    10: (-1.1026, -7.018e-02, 2.4276e-03, 4.8812e-04, -8.9448e-04, 6.0265e-04, -1.8977e-04, 2.1897e-05),
    11: (0.0, 2.1556e-02, -2.863e-02, 8.988e-03, -1.5677e-03, 1.729e-04, -1.5163e-05, 7.4422e-07),
    12: (-1.9556, 2.153e-02, -1.5781e-02, 5.8105e-03, -9.9084e-04, 8.9604e-05, -4.2331e-06, 8.4029e-08),
    13: (-2.4113, 6.6388e-03, -8.0344e-03, 2.6544e-03, -5.1407e-04, 5.2412e-05, -2.6794e-06, 5.9294e-08),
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
