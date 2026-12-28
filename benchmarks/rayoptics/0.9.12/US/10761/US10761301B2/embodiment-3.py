"""US10761301B2/embodiment-3: miniature camera lens, 6 elements, 3.381 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.381 / 2
HALF_FIELD = 40.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.03, None),  # 1: stop
    (2.767, 0.215, (1.671, 19.243)),
    (1.485, 0.035, None),
    (1.568, 0.631, (1.835, 42.725)),
    (10.501, 0.154, None),  # 5
    (7.089, 0.319, (1.661, 20.373)),
    (8.84, 0.365, None),
    (-4.519, 0.54, (1.816, 46.621)),
    (-2.428, 0.289, None),
    (-1.139, 0.342, (1.671, 19.243)),  # 10
    (-1.402, 0.035, None),
    (2.224, 0.689, (1.535, 56.093)),
    (1.317, 0.774, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-7.1362, -1.5263e-01, 1.2192e-01, -9.347e-02, -1.462e-02, 5.6364e-02, 1.6135e-02, -3.0941e-02),
    3: (-7.3936, -1.641e-01, 1.9549e-01, -6.7936e-02, -2.1719e-01, 1.3227e-01, 2.1302e-01, -1.8434e-01),
    4: (0.80374, -1.896e-01, 2.1178e-01, -9.7462e-02, -1.5996e-01, 4.8559e-02, 2.1316e-01, -1.7325e-01),
    5: (-48.869, -5.0541e-02, 4.0708e-02, 1.8047e-02, -7.4936e-02, -6.177e-03, -7.05e-02, 6.4703e-02),
    6: (16.849, -1.412e-01, 2.0113e-02, 2.5955e-02, 7.7874e-02, -2.7554e-01, 5.0573e-02, 1.1452e-01),
    7: (52.203, -7.4378e-02, 2.1032e-02, 4.0671e-02, 2.3615e-02, -2.6796e-02, -7.5086e-02, 9.9578e-02),
    8: (0.0, -1.1995e-01, -5.044e-03, 1.0391e-02, 4.8659e-04, 1.5112e-02, -3.4076e-02, 1.7466e-02),
    9: (1.9928, -1.1869e-01, 4.5184e-02, 1.453e-02, -9.5945e-03, -6.384e-03, 2.2345e-03, 1.5993e-03),
    10: (-4.83, -7.7252e-02, 6.0068e-02, -2.7348e-02, -8.8525e-03, 4.4063e-05, 8.3639e-04, 3.3501e-04),
    11: (-5.1192, 8.0294e-02, -3.8816e-02, 1.7962e-03, 1.1744e-03, 2.1382e-04, 7.6495e-05, -4.3936e-05),
    12: (-8.9526, -1.1518e-01, 2.0635e-02, -6.4615e-05, -2.8746e-05, -1.4e-05, -4.8257e-06, 5.4899e-07),
    13: (-6.6652, -5.3074e-02, 1.1398e-02, -2.392e-03, 2.773e-04, -8.3742e-06, -2.1594e-06, 1.9262e-07),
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
