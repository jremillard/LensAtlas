"""US11194130B2/embodiment-2: miniature camera lens, 7 elements, 4.835 mm, f/1.43. RayOptics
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
EPD = 4.835 / 1.43
HALF_FIELD = 39.07

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.615, None),  # 1: stop
    (2.235, 1.148, (1.5444, 55.82)),
    (4.144, 0.034, None),
    (3.449, 0.264, (1.661, 20.53)),
    (3.436, 0.542, None),  # 5
    (9.375, 0.241, (1.661, 20.53)),
    (5.528, 0.051, None),
    (8.855, 0.508, (1.5444, 55.82)),
    (9.098, 0.17, None),
    (3.591, 0.381, (1.704, 39.38)),  # 10
    (2.294, 0.166, None),
    (1.613, 0.598, (1.5444, 55.82)),
    (-18.414, 0.751, None),
    (-2.853, 0.463, (1.5346, 55.69)),
    (11.361, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.132, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.28716, -2.7608e-03, 5.1712e-04, -1.4816e-03, 1.0568e-03, -6.165e-04, 2.1722e-04, -3.4809e-05),
    3: (-42.745, -6.8579e-02, 5.6968e-02, -2.0177e-02, 3.6222e-03, -1.3811e-03, 6.1313e-04, -8.7018e-05),
    4: (3.106, -1.552e-01, 9.5011e-02, -3.4276e-02, 9.5488e-03, -5.6263e-03, 2.3236e-03, -3.2692e-04),
    5: (2.4468, -3.6899e-02, -1.0643e-02, 7.2879e-02, -1.0208e-01, 7.796e-02, -3.2129e-02, 5.5694e-03),
    6: (24.51, -4.4429e-02, 4.4788e-02, -1.4592e-01, 1.802e-01, -1.2323e-01, 4.1809e-02, -5.2574e-03),
    7: (-74.331, -2.9112e-02, 9.3395e-02, -1.969e-01, 1.8267e-01, -1.0086e-01, 3.1115e-02, -3.9207e-03),
    8: (18.455, -7.9112e-02, 1.0183e-01, -1.1709e-01, 6.6559e-02, -1.8544e-02, 2.4136e-03, -1.0487e-04),
    9: (-58.56, -6.0501e-02, 2.7824e-02, -3.0958e-02, 1.302e-02, 7.0053e-04, -1.7818e-03, 3.2223e-04),
    10: (-53.696, -1.5001e-02, -1.3544e-02, 4.0449e-02, -4.184e-02, 1.8815e-02, -3.9175e-03, 3.0889e-04),
    11: (-17.553, -1.3389e-01, 5.8696e-02, 1.6101e-02, -3.2482e-02, 1.4367e-02, -2.694e-03, 1.8655e-04),
    12: (-6.3918, 1.2208e-02, -1.0585e-01, 9.0293e-02, -4.1283e-02, 9.8156e-03, -1.1572e-03, 5.4825e-05),
    13: (49.13, 8.2216e-02, -1.2781e-01, 7.5992e-02, -2.5327e-02, 4.7372e-03, -4.5652e-04, 1.7576e-05),
    14: (-0.84607, -1.2838e-01, 4.6852e-02, -4.9097e-03, -1.9297e-04, 8.548e-05, -6.949e-06, 1.923e-07),
    15: (-35.691, -8.1833e-02, 3.4179e-02, -8.2671e-03, 1.1691e-03, -9.6932e-05, 4.3725e-06, -8.1525e-08),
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
