"""US11243381B2/embodiment-2: miniature camera lens, 6 elements, 3.721 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.721 / 2.4
HALF_FIELD = 40.425

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.189, None),  # 1: stop
    (1.361, 0.303, (1.5439, 55.95)),
    (1.461, 0.05, None),
    (1.437, 0.324, (1.5439, 55.95)),
    (3.63, 0.186, None),  # 5
    (-9.258, 0.409, (1.5439, 55.95)),
    (-1.616, 0.177, None),
    (-1.213, 0.373, (1.6713, 19.24)),
    (-2.519, 0.338, None),
    (-4.872, 0.617, (1.6713, 19.24)),  # 10
    (-1.845, 0.393, None),
    (-4.5, 0.3, (1.615, 25.92)),
    (2.125, 0.068, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.698, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (1.3715, -1.0851e-01, 1.2853e-02, -3.5244e-01, 1.8672e-01, -1.4183e-01, 2.667e-01, -8.2431e-01, 0.0, 0.0),
    3: (0.0, -2.0255e-01, 5.9164e-02, -3.1564e-01, 6.2464e-02, -8.8772e-03, -3.8213e-04, -1.0794e-03, 0.0, 0.0),
    4: (0.0, -1.9127e-01, 2.0053e-02, -2.1426e-01, 1.9664e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (0.0, -8.1634e-02, 1.0926e-01, -8.5278e-01, 2.0175e+00, -1.4523e+00, 0.0, 0.0, 0.0, 0.0),
    6: (0.0, -1.1982e-01, 2.8198e-01, -1.1312e+00, 1.9657e+00, -8.4619e-01, -9.3899e-01, 0.0, 0.0, 0.0),
    7: (0.58904, 1.9783e-01, -5.2545e-01, 1.4033e+00, -2.7019e+00, 2.7618e+00, -1.4926e+00, 0.0, 0.0, 0.0),
    8: (0.82363, 5.6977e-01, -1.9313e+00, 5.4477e+00, -9.5471e+00, 8.9033e+00, -3.1724e+00, 0.0, 0.0, 0.0),
    9: (0.0, 3.2759e-01, -9.7816e-01, 1.0005e+00, 4.183e-01, -2.1881e+00, 2.0568e+00, -6.2607e-01, 0.0, 0.0),
    10: (0.0, 1.8017e-01, -1.0829e-01, -2.2204e+00, 7.9207e+00, -1.4431e+01, 1.5506e+01, -9.8811e+00, 3.4347e+00, -4.9703e-01),
    11: (0.32266, 2.0447e-01, -1.5963e-01, -4.1749e-01, 1.1531e+00, -1.3591e+00, 9.1228e-01, -3.5487e-01, 7.423e-02, -6.4367e-03),
    12: (0.0, -2.1265e-01, -1.1596e-01, 2.1615e-01, -1.1784e-01, 3.4895e-02, -5.874e-03, 5.1421e-04, -1.9659e-05, 3.843e-07),
    13: (-0.67776, -3.637e-01, 2.3263e-01, -1.1336e-01, 3.9805e-02, -9.7276e-03, 1.5518e-03, -1.5166e-04, 8.4643e-06, -2.191e-07),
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
