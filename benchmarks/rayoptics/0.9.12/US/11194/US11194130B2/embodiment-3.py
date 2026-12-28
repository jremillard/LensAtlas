"""US11194130B2/embodiment-3: miniature camera lens, 7 elements, 4.839 mm, f/1.43. RayOptics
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
EPD = 4.839 / 1.43
HALF_FIELD = 39.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.632, None),  # 1: stop
    (2.283, 1.14, (1.5444, 55.82)),
    (4.391, 0.057, None),
    (3.564, 0.454, (1.661, 20.53)),
    (3.429, 0.446, None),  # 5
    (8.317, 0.352, (1.661, 20.53)),
    (6.971, 0.094, None),
    (46.964, 0.694, (1.5444, 55.82)),
    (-34.364, 0.22, None),
    (8.641, 0.084, (2.1042, 17.02)),  # 10
    (5.934, 0.135, None),
    (2.22, 0.587, (1.5444, 55.82)),
    (-11.004, 0.552, None),
    (-4.474, 0.466, (1.5346, 55.69)),
    (3.09, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.183, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.34755, -4.682e-03, -3.4501e-05, -1.7102e-03, 1.1759e-03, -6.6858e-04, 1.9253e-04, -2.844e-05),
    3: (-57.444, -6.5808e-02, 4.9658e-02, -1.8747e-02, 4.3755e-03, -1.438e-03, 4.8651e-04, -6.923e-05),
    4: (3.6329, -1.4602e-01, 8.9356e-02, -3.3079e-02, 9.3209e-03, -5.375e-03, 2.5e-03, -4.4145e-04),
    5: (2.9136, -3.0178e-02, -1.3676e-02, 7.2735e-02, -1.0016e-01, 7.7168e-02, -3.1961e-02, 5.5869e-03),
    6: (33.727, -4.9205e-02, 4.4039e-02, -1.4359e-01, 1.8021e-01, -1.2363e-01, 4.1669e-02, -5.458e-03),
    7: (-10.455, -5.0973e-02, 9.8012e-02, -1.9265e-01, 1.824e-01, -1.0158e-01, 3.0736e-02, -3.8511e-03),
    8: (230.77, -6.9262e-02, 9.4815e-02, -1.1854e-01, 6.9779e-02, -1.9489e-02, 2.6318e-03, -1.8147e-04),
    9: (244.73, -9.7033e-02, 3.4972e-02, -3.1267e-02, 1.3107e-02, 1.0633e-03, -1.6801e-03, 2.6267e-04),
    10: (-211.79, -3.6857e-02, -8.3013e-03, 3.9994e-02, -4.2294e-02, 1.8747e-02, -3.9024e-03, 3.1472e-04),
    11: (-0.66905, -1.1812e-01, 5.1472e-02, 1.5425e-02, -3.2469e-02, 1.4377e-02, -2.6934e-03, 1.8725e-04),
    12: (-9.5536, 1.6321e-02, -1.0111e-01, 9.0097e-02, -4.1399e-02, 9.8091e-03, -1.1574e-03, 5.4759e-05),
    13: (11.857, 8.8802e-02, -1.2815e-01, 7.5922e-02, -2.5339e-02, 4.7362e-03, -4.5649e-04, 1.7649e-05),
    14: (0.058492, -1.3306e-01, 4.6719e-02, -4.9081e-03, -1.9204e-04, 8.5649e-05, -6.9366e-06, 1.9061e-07),
    15: (-15.461, -7.9687e-02, 3.3998e-02, -8.2692e-03, 1.1698e-03, -9.6889e-05, 4.3691e-06, -8.2667e-08),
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
