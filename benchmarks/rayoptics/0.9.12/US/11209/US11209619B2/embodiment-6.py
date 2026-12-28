"""US11209619B2/embodiment-6: miniature camera lens, 3 elements, 2.295 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.295 / 2.2
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.094, None),  # 1: stop
    (1.052, 0.611, (1.5446, 56.04)),
    (91.521, 0.176, None),
    (-0.795, 0.333, (1.6614, 20.41)),
    (-1.316, 0.346, None),  # 5
    (0.753, 0.343, (1.5352, 56.12)),
    (0.832, 0.746, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.176, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-41.325, 3.0633e+00, -2.268e+01, 1.0269e+02, -1.2737e+02, -9.4541e+02, 4.163e+03, -5.1254e+03),
    3: (956.51, -2.0468e+00, 3.3345e+01, -4.6814e+02, 3.5831e+03, -1.5712e+04, 3.6938e+04, -3.5983e+04),
    4: (-22.881, -5.8428e+00, 4.1439e+01, -2.699e+02, 1.3266e+03, -4.4448e+03, 1.0214e+04, -1.2229e+04),
    5: (0.64452, -9.1174e-01, -5.0463e-01, 5.2621e+01, -3.6372e+02, 1.2942e+03, -2.2721e+03, 1.5489e+03),
    6: (-4.4191, -5.0911e-01, 3.2927e-01, -1.1683e-02, -2.3267e-02, -5.7405e-02, 4.4752e-02, -8.6939e-03),
    7: (-0.86872, -9.3602e-01, 8.0503e-01, -4.7687e-01, 9.2224e-02, 7.436e-02, -5.1566e-02, 9.3848e-03),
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
