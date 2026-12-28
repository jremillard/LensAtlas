"""US11366291B2/embodiment-1: miniature camera lens, 3 elements, 2.162 mm, f/2.44. RayOptics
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
EPD = 2.162 / 2.44
HALF_FIELD = 39.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.044, None),  # 1: stop
    (1.196, 0.491, (1.5444, 55.82)),
    (-3.235, 0.261, None),
    (-0.665, 0.231, (1.6449, 22.54)),
    (-1.92, 0.21, None),  # 5
    (0.823, 0.793, (1.5444, 55.82)),
    (1.373, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.372, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.41202, -5.6227e-02, -1.1051e+01, 3.0868e+02, -5.0421e+03, 4.8672e+04, -2.8888e+05, 1.04e+06, -2.103e+06, 1.8518e+06),
    3: (-0.81263, -1.0048e+00, -3.6961e+00, 1.5157e+02, -2.5252e+03, 2.2595e+04, -1.2045e+05, 3.8885e+05, -7.0764e+05, 5.578e+05),
    4: (0.243, -3.3547e+00, 3.2317e+01, -7.3646e+01, -1.9985e+03, 3.3393e+04, -2.4104e+05, 9.4445e+05, -1.9697e+06, 1.724e+06),
    5: (5.165, -4.3506e+00, 3.7175e+01, -2.4653e+02, 1.4382e+03, -6.1533e+03, 1.8931e+04, -3.9438e+04, 4.8373e+04, -2.5831e+04),
    6: (-8.2064, -1.3527e+00, 5.2548e+00, -1.5728e+01, 3.4951e+01, -5.4439e+01, 5.6748e+01, -3.7431e+01, 1.4064e+01, -2.2861e+00),
    7: (-0.58478, -6.6133e-01, 7.2546e-01, -6.0733e-01, 2.0276e-01, 1.6103e-01, -2.3901e-01, 1.305e-01, -3.5193e-02, 3.8776e-03),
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
