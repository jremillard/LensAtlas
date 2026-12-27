"""US11366292B2/embodiment-1: miniature camera lens, 3 elements, 2.22 mm, f/2.46. RayOptics 0.9.12.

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
EPD = 2.22 / 2.46
HALF_FIELD = 38.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.505, None),  # 1: stop
    (3.431, 0.523, (1.5444, 55.82)),
    (-1.615, 0.495, None),
    (-0.661, 0.23, (1.661, 20.53)),
    (-1.212, 0.244, None),  # 5
    (1.03, 0.976, (1.5346, 55.69)),
    (2.243, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.352, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-99.0, 9.6385e-02, -4.177e+00, 5.7666e+01, -6.1344e+02, 4.0917e+03, -1.705e+04, 4.3082e+04, -6.0461e+04, 3.616e+04),
    3: (-47.867, -1.6839e+00, 1.0088e+01, -8.2284e+01, 6.248e+02, -3.8078e+03, 1.6116e+04, -4.1503e+04, 5.4297e+04, -2.3278e+04),
    4: (-5.9175, -1.5811e+00, 5.2063e-01, 6.9548e+01, -6.6453e+02, 3.8669e+03, -1.4068e+04, 3.0588e+04, -3.6378e+04, 1.8261e+04),
    5: (-22.397, -1.7566e+00, 7.8782e+00, -4.1596e+01, 2.3397e+02, -9.2298e+02, 2.4321e+03, -4.0631e+03, 3.8416e+03, -1.5532e+03),
    6: (-6.5495, -1.1006e-02, -7.91e-01, 2.9317e+00, -6.113e+00, 8.1176e+00, -6.9008e+00, 3.6178e+00, -1.0626e+00, 1.3341e-01),
    7: (-1.0842, 2.4442e-01, -1.0848e+00, 1.9041e+00, -2.0619e+00, 1.4374e+00, -6.4157e-01, 1.7649e-01, -2.7193e-02, 1.7921e-03),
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
