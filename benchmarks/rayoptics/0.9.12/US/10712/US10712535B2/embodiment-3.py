"""US10712535B2/embodiment-3: miniature camera lens, 6 elements, 4.01 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 4.01 / 2.2
HALF_FIELD = 44.385

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2, None),  # 1: stop
    (2.088, 0.361, (1.618, 63.33)),
    (5.212, 0.045, None),
    (3.459, 0.205, (1.8929, 20.36)),
    (3.161, 0.355, None),  # 5
    (-4.402, 0.21, (1.6713, 19.24)),
    (-14.777, 0.083, None),
    (5.959, 0.497, (1.5352, 56.09)),
    (-14.69, 0.78, None),
    (18.309, 0.721, (1.5352, 56.09)),  # 10
    (-1.85, 0.726, None),
    (-1.719, 0.25, (1.5352, 56.09)),
    (4.559, 0.196, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.25746, 2.8368e-03, 4.4092e-03, -1.4921e-02, 1.4202e-02, 1.9446e-03, -7.9172e-03, 4.5837e-03),
    3: (-55.472, -8.1684e-03, -7.7229e-03, 2.2095e-02, 1.0738e-02, -2.1563e-03, -1.1175e-02, 7.6191e-03),
    4: (-12.048, -3.7588e-02, -9.6335e-03, 2.8378e-02, 1.7125e-02, -4.3987e-03, -8.4011e-03, 1.2376e-03),
    5: (0.50287, -4.4268e-02, -3.0044e-02, 1.355e-02, 1.3393e-02, -1.6659e-03, -8.2269e-03, 5.1257e-03),
    6: (13.509, 6.8055e-03, -2.8653e-03, -7.577e-03, -1.0168e-03, -2.3392e-03, 1.1139e-03, 1.2604e-02),
    7: (95.0, -3.506e-02, 5.5701e-02, 1.4766e-02, -1.3465e-02, -3.0128e-04, -4.1911e-04, 1.5534e-03),
    8: (-39.533, -9.323e-02, 4.6875e-02, -7.2656e-04, -1.4727e-03, -2.6498e-04, -2.7253e-04, 1.0946e-04),
    9: (0.0, -5.9434e-02, -2.0022e-03, -5.9576e-03, 4.212e-03, 2.8739e-05, -1.8195e-04, 1.5845e-04),
    10: (63.286, -3.6263e-02, 1.0967e-02, -3.3205e-03, -3.9314e-05, 6.8798e-05, 6.1186e-07, 2.6548e-08),
    11: (-0.61121, 2.0382e-02, 6.1837e-03, -6.3567e-04, -4.0949e-06, -1.0869e-06, -4.1237e-08, -7.1181e-09),
    12: (-2.6907, -2.4669e-02, 5.163e-03, 1.4275e-04, -6.0002e-05, 1.4992e-06, -1.567e-09, 3.0212e-10),
    13: (0.7462, -3.3817e-02, 3.1593e-03, -1.7741e-04, 8.3951e-06, -5.8993e-06, 8.2576e-07, -3.3531e-08),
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
