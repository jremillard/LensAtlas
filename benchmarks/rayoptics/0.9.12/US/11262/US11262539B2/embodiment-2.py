"""US11262539B2/embodiment-2: miniature camera lens, 6 elements, 3.686 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.686 / 1.9
HALF_FIELD = 43.615

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.143, None),  # 1: stop
    (2.454, 0.216, (1.485, 52.47)),
    (2.878, 0.079, None),
    (3.893, 0.766, (1.761, 44.95)),
    (44.52, 0.047, None),  # 5
    (5.785, 0.376, (1.611, 19.78)),
    (2.64, 0.216, None),
    (8.761, 0.377, (1.733, 70.09)),
    (-9.246, 0.459, None),
    (-3.686, 0.261, (1.604, 30.67)),  # 10
    (-7.883, 0.287, None),
    (1.103, 0.713, (1.54, 61.03)),
    (1.023, 0.55, None),
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.545, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34773, -1.2911584e-02, 1.399675e-03, -1.8343538e-02, 9.331399e-03, -1.3838475e-02, 7.53374e-04, -3.224295e-03),
    3: (3.0607, -2.8629464e-02, -4.651702e-02, 4.299336e-02, 6.151705e-03, -1.4456542e-02, 8.03932e-04, -6.182758e-03),
    4: (-1.4009, 1.5066833e-02, -3.8519609e-02, 5.98144e-03, 4.2601405e-02, -2.4506651e-02, -1.41434e-03, 3.41498e-04),
    5: (447.59, -1.8052488e-02, 8.184053e-03, -1.286411e-01, 7.4406268e-02, 1.5435686e-02, -1.3969971e-02, 2.51763e-04),
    6: (14.497, -1.139691e-01, 7.016607e-03, -3.5456516e-02, -3.2481206e-02, 8.5623001e-02, -3.1567164e-02, 7.96334e-04),
    7: (-17.276, -1.581768e-02, 3.4517466e-02, -1.3026794e-01, 1.907092e-01, -1.3461078e-01, 3.1408526e-02, 1.923733e-03),
    8: (-2.8502, -2.5712302e-02, -1.5260769e-02, 6.9495679e-02, -5.7494468e-02, -5.54852e-04, 2.6389217e-02, -1.2599524e-02),
    9: (24.316, -2.2927886e-02, -6.3961234e-02, 1.3133828e-01, -9.6435832e-02, 4.1722923e-02, -7.346792e-03, -2.45481e-04),
    10: (-50.086, 1.1917924e-01, -2.8951583e-01, 3.9465948e-01, -4.3850814e-01, 3.0489718e-01, -1.1605081e-01, 1.806975e-02),
    11: (-670.81, -9.7777631e-02, 2.0595794e-01, -2.6274833e-01, 1.7464139e-01, -6.5176305e-02, 1.27e-02, -9.89e-04),
    12: (-5.2228, -9.7777631e-02, 2.8986369e-02, -3.49325e-03, 3.84403e-05, 4.71e-05, 2.74e-06, -1.03e-06),
    13: (-4.8422, -1.3304659e-01, 1.6906684e-02, -2.664855e-03, 1.88129e-04, 2.52e-06, -8.13e-07, -2.48e-09),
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
