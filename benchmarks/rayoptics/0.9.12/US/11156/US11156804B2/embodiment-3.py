"""US11156804B2/embodiment-3: miniature camera lens, 6 elements, 3.65 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.65 / 2.05
HALF_FIELD = 38.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.08, None),  # 1: stop
    (1.786, 0.22, (1.64, 23.529)),
    (1.129, 0.057, None),
    (1.712, 0.27, (1.545, 55.987)),
    (3.576, 0.036, None),  # 5
    (2.06, 0.469, (1.618, 63.334)),
    (-38.213, 0.793, None),
    (-10.202, 0.431, (1.545, 55.987)),
    (-3.272, 0.328, None),
    (-0.907, 0.242, (1.636, 23.972)),  # 10
    (-1.071, 0.03, None),
    (2.549, 0.742, (1.804, 46.583)),
    (1.414, 0.776, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-8.8426, -1.5085e-01, 2.1451e-01, -2.6705e-01, 1.563e-01, 9.943e-02, -1.2821e-01, 2.4649e-02),
    3: (-4.3427, -2.3383e-01, 2.4768e-01, -7.5939e-02, -2.3423e-01, 2.179e-01, 4.1131e-01, -4.0364e-01),
    4: (1.6866, -2.2462e-01, 2.1534e-01, -1.0543e-01, -3.639e-01, 1.1961e-01, 6.1343e-01, -5.2701e-01),
    5: (0.0, 1.5395e-02, 2.4721e-01, -3.5744e-01, 7.0309e-02, 1.5725e-02, -1.3891e-03, -3.0517e-02),
    6: (1.9388, -5.7197e-02, 2.7549e-03, -2.0826e-02, -7.888e-02, 5.9673e-02, 3.1125e-02, -9.6445e-02),
    7: (0.0, -6.3067e-02, 3.3068e-02, -1.6126e-01, 1.5287e-01, -2.6575e-02, -5.0713e-02, 2.4461e-04),
    8: (0.0, -5.2932e-02, 2.7402e-03, -8.4921e-02, 2.529e-03, 3.7593e-02, -5.5501e-02, 2.771e-02),
    9: (5.5991, -7.9196e-03, 1.4432e-02, 2.1537e-04, -3.1936e-02, 2.1719e-03, 8.0639e-03, 1.6268e-03),
    10: (-5.2638, -1.0003e-01, 2.6269e-02, -4.1047e-02, 5.0778e-03, 7.8965e-03, -1.0015e-02, 5.9679e-03),
    11: (-4.6419, -1.6729e-02, -3.6264e-02, 6.7923e-03, 3.3769e-03, 1.8579e-03, 6.906e-04, -4.447e-04),
    12: (-29.366, -1.0776e-01, 1.4687e-02, 6.818e-04, 2.0848e-04, -3.4942e-05, -2.7598e-05, 5.0641e-06),
    13: (-9.2991, -5.2562e-02, 1.0778e-02, -1.8591e-03, 1.298e-04, 1.8929e-06, -1.6805e-07, -8.8467e-08),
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
