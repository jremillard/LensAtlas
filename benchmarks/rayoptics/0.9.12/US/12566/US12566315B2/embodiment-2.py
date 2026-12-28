"""US12566315B2/embodiment-2: telephoto lens, 4 elements, 11.77 mm, f/3.46. RayOptics 0.9.12.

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
EPD = 11.77 / 3.46
HALF_FIELD = 9.75

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.426, None),  # 1: stop
    (3.195, 1.503, (1.5444, 55.82)),
    (-14.09, 0.1, None),
    (-6.442, 0.998, (1.64, 23.54)),
    (29.81, 1.553, None),  # 5
    (-29.179, 0.656, (1.5444, 55.82)),
    (7.564, 0.054, None),
    (3.451, 1.183, (1.661, 20.53)),
    (3.761, 3.842, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 10
    (0.0, 0.951, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.82571, -5.8435e-03, -3.9571e-03, 6.1007e-03, -5.4417e-03, 2.4167e-03, -4.7544e-04, -1.4308e-05, 2.069e-05, -2.3548e-06),
    3: (-10.843, 2.7785e-02, -1.5124e-01, 3.72e-01, -4.931e-01, 3.845e-01, -1.8234e-01, 5.1711e-02, -8.0537e-03, 5.2908e-04),
    4: (-33.67, 3.0882e-02, -1.4917e-01, 3.7605e-01, -5.1885e-01, 4.2304e-01, -2.102e-01, 6.2566e-02, -1.0246e-02, 7.0932e-04),
    5: (-98.938, 2.7064e-02, -5.4051e-02, 1.3391e-01, -2.2818e-01, 2.3868e-01, -1.5369e-01, 5.94e-02, -1.2614e-02, 1.1286e-03),
    6: (38.74, 8.1156e-02, -1.5587e-01, 3.788e-01, -7.8733e-01, 1.1164e+00, -1.0295e+00, 5.8409e-01, -1.8357e-01, 2.4274e-02),
    7: (25.454, 1.3737e-01, -5.4745e-01, 1.7164e+00, -3.594e+00, 4.9759e+00, -4.4672e+00, 2.4724e+00, -7.6096e-01, 9.9138e-02),
    8: (0.62607, 2.27e-02, -3.8378e-01, 1.3326e+00, -2.8443e+00, 3.9446e+00, -3.511e+00, 1.9167e+00, -5.8094e-01, 7.4594e-02),
    9: (-44.34, 6.1575e-02, -1.6122e-01, 3.2356e-01, -5.1576e-01, 5.8571e-01, -4.443e-01, 2.1177e-01, -5.7084e-02, 6.6227e-03),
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
