"""US11194124B2/embodiment-1: miniature camera lens, 7 elements, 5.549 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 5.549 / 1.9
HALF_FIELD = 35.37

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.226, None),  # 1: stop
    (2.537, 0.547, (1.5439, 55.95)),
    (5.184, 0.336, None),
    (4.168, 0.594, (1.5439, 55.95)),
    (-26.97, 0.055, None),  # 5
    (65.382, 0.23, (1.6713, 19.24)),
    (8.367, 0.38, None),
    (-12.936, 0.849, (1.7174, 29.5)),
    (-3.795, 0.283, None),
    (-2.645, 1.059, (1.6397, 23.53)),  # 10
    (-2.424, 0.035, None),
    (-8.043, 0.94, (1.7174, 29.5)),
    (-15.038, 0.328, None),
    (-4.655, 0.39, (1.6713, 19.24)),
    (4.473, 0.16, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.622, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -1.527e-02, -5.5978e-03, -1.3828e-03, -8.6345e-04, 1.0429e-04, 7.5417e-05, 2.0813e-06),
    3: (0.0, -3.2285e-02, -6.1582e-03, -1.8579e-04, 1.3838e-04, 5.1707e-04, -1.4672e-04, 7.1344e-06),
    4: (0.0, -1.9875e-02, -1.7017e-03, 3.4355e-03, 2.0211e-03, -4.4666e-04, -4.3466e-05, 9.05e-07),
    5: (0.0, -1.3741e-02, -3.5011e-03, 9.6905e-04, 6.2367e-04, 1.2455e-04, 6.4706e-05, -4.4812e-05),
    6: (0.0, 8.7927e-03, -4.4599e-02, 4.732e-02, -4.6722e-02, 3.0101e-02, -9.3573e-03, 1.1088e-03),
    7: (0.0, 2.0436e-02, -7.0286e-02, 8.8097e-02, -9.0338e-02, 5.659e-02, -1.76e-02, 2.2379e-03),
    8: (0.0, -1.1673e-02, -1.7645e-02, 1.657e-02, -2.7475e-02, 1.8598e-02, -4.8142e-03, 3.932e-04),
    9: (0.0, -8.2343e-03, -2.0078e-02, 3.0408e-02, -3.6806e-02, 2.1933e-02, -6.1079e-03, 6.4717e-04),
    10: (0.0, -1.1174e-02, -1.2621e-02, 4.9808e-02, -6.6538e-02, 3.8905e-02, -1.0771e-02, 1.1338e-03),
    11: (0.0, -7.0789e-02, 1.4988e-01, -1.0044e-01, 3.6875e-02, -7.9023e-03, 9.1996e-04, -4.4155e-05),
    12: (0.0, -8.7188e-02, 1.2898e-01, -9.3272e-02, 3.6874e-02, -8.544e-03, 1.0683e-03, -5.4862e-05),
    13: (0.0, 6.9945e-02, -3.4999e-02, 9.1083e-03, -1.5438e-03, 1.6295e-04, -9.7141e-06, 2.4734e-07),
    14: (0.0, 9.4994e-02, -4.9869e-02, 1.3738e-02, -2.3658e-03, 2.586e-04, -1.6462e-05, 4.5759e-07),
    15: (0.0, -1.9009e-02, -1.9902e-03, 4.8505e-04, -9.1757e-06, -3.9177e-06, 3.1298e-07, -7.0873e-09),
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
