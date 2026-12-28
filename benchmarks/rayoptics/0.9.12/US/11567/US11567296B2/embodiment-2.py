"""US11567296B2/embodiment-2: miniature camera lens, 4 elements, 2.808 mm, f/2.04. RayOptics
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
EPD = 2.808 / 2.04
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.14, None),  # 1: stop
    (1.528, 0.759, (1.5444, 55.82)),
    (-13.487, 0.267, None),
    (-1.969, 0.373, (1.6359, 23.82)),
    (-12.614, 0.246, None),  # 5
    (6.448, 0.657, (1.5444, 55.82)),
    (-0.813, 0.076, None),
    (3.024, 0.315, (1.5438, 56.03)),
    (0.563, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.367, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-5.4508, 1.117e-01, 7.1354e-01, -7.6533e+00, 3.5458e+01, -8.9505e+01, 1.1602e+02, -6.0915e+01),
    3: (-389.83, -2.5161e-01, -1.0676e-01, 4.0786e-02, -9.0888e-01, 2.4631e+00, -1.6716e-01, -3.0983e+00),
    4: (-12.922, -6.8273e-01, 7.0158e-01, -2.5226e+00, 1.0592e+01, -2.1453e+01, 2.5675e+01, -1.5112e+01),
    5: (-13.701, -1.875e-01, -8.3992e-01, 5.4376e+00, -1.4614e+01, 2.2458e+01, -1.7874e+01, 5.7001e+00),
    6: (-180.63, 1.8975e-01, -6.3765e-01, 1.1639e+00, -1.205e+00, 7.0137e-01, -2.0992e-01, 2.1982e-02),
    7: (-1.1361, 8.5652e-01, -1.6825e+00, 2.2251e+00, -1.6522e+00, 6.9144e-01, -1.5692e-01, 1.5261e-02),
    8: (-200.74, -3.2423e-01, -8.3737e-02, 4.4959e-01, -3.5549e-01, 1.3231e-01, -2.4639e-02, 1.8588e-03),
    9: (-4.9106, -3.0067e-01, 2.9931e-01, -2.1557e-01, 1.0291e-01, -3.04e-02, 4.8959e-03, -3.2404e-04),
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
