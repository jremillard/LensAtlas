"""US11733480B2/embodiment-1: miniature camera lens, 5 elements, 3.59 mm, f/2.05. RayOptics 0.9.12.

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
EPD = 3.59 / 2.05
HALF_FIELD = 41.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.257, None),  # 1: stop
    (1.37, 0.543, (1.5444, 55.82)),
    (8.911, 0.057, None),
    (-30.573, 0.21, (1.661, 20.53)),
    (6.727, 0.346, None),  # 5
    (13.034, 0.24, (1.661, 20.53)),
    (5.314, 0.217, None),
    (-10.859, 0.901, (1.5444, 55.82)),
    (-1.592, 0.501, None),
    (3.896, 0.454, (1.5444, 55.82)),  # 10
    (1.06, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.444, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.16822, 1.164e-02, -3.4005e-01, 2.9601e+00, -1.5201e+01, 4.7175e+01, -9.0705e+01, 1.0507e+02, -6.7232e+01, 1.8202e+01),
    3: (-5.8728, -3.5451e-02, -5.7815e-01, 4.9387e+00, -1.6849e+01, 2.5931e+01, -9.259e+00, -2.5019e+01, 3.3033e+01, -1.232e+01),
    4: (-348.0, 4.965e-02, -8.712e-01, 9.3046e+00, -4.1038e+01, 1.0294e+02, -1.57e+02, 1.448e+02, -7.4636e+01, 1.6671e+01),
    5: (48.513, -2.8443e-02, 1.0313e+00, -7.6392e+00, 4.4088e+01, -1.623e+02, 3.6938e+02, -5.0198e+02, 3.7386e+02, -1.1742e+02),
    6: (17.543, -4.9862e-01, 2.0726e+00, -1.4744e+01, 7.2286e+01, -2.3198e+02, 4.7669e+02, -6.0428e+02, 4.3069e+02, -1.3217e+02),
    7: (23.452, -4.3712e-01, 8.1485e-01, -2.5007e+00, 6.4297e+00, -1.1826e+01, 1.4773e+01, -1.1716e+01, 5.3103e+00, -1.0553e+00),
    8: (51.117, -1.6375e-01, 2.9591e-01, -6.5297e-01, 1.1818e+00, -1.2457e+00, 7.7657e-01, -2.8747e-01, 5.8625e-02, -5.0625e-03),
    9: (-0.39458, -1.0389e-01, 2.1527e-01, -2.3914e-01, 1.5656e-01, -2.4192e-02, -2.3942e-02, 1.3856e-02, -2.891e-03, 2.2021e-04),
    10: (-99.0, -5.1445e-01, 5.6773e-01, -4.7058e-01, 2.846e-01, -1.187e-01, 3.2833e-02, -5.701e-03, 5.593e-04, -2.3577e-05),
    11: (-7.4317, -1.7608e-01, 1.4616e-01, -8.6782e-02, 3.4823e-02, -9.4918e-03, 1.7268e-03, -2.0034e-04, 1.3356e-05, -3.8709e-07),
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
