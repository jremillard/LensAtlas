"""US11340432B2/embodiment-1: miniature camera lens, 7 elements, 3.787 mm, f/1.66. RayOptics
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
EPD = 3.787 / 1.66
HALF_FIELD = 41.695

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.144, None),  # 1: stop
    (2.415, 0.351, (1.5467, 55.82)),
    (10.229, 0.025, None),
    (8.68, 0.469, (1.5464, 55.93)),
    (-12.252, 0.028, None),  # 5
    (3.382, 0.152, (1.8555, 23.7)),
    (2.189, 0.462, None),
    (-24.223, 0.708, (1.8177, 41.04)),
    (-2.824, 0.148, None),
    (-1.439, 0.253, (1.6417, 23.97)),  # 10
    (-2.399, 0.281, None),
    (2.328, 0.538, (1.5464, 55.93)),
    (3.032, 0.535, None),
    (4.844, 0.62, (1.5371, 55.69)),
    (1.739, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.197, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.263, -2.8947e-02, 6.8829e-03, -8.1703e-02, 8.5992e-02, -5.5136e-02, 2.1741e-02, -2.6063e-03, 3.5239e-04, -4.7734e-04),
    3: (-264.0, -1.3812e-02, -6.6377e-03, -2.6101e-03, 4.8771e-04, 1.1919e-03, 1.1838e-03, 7.1659e-04, 5.231e-05, -4.7139e-04),
    4: (46.429, 1.0465e-02, 1.535e-02, 1.0339e-02, -1.6561e-03, -5.0912e-03, -2.4192e-03, 1.3109e-03, 1.8966e-03, -7.7391e-04),
    5: (-902.75, -5.6678e-02, 1.2012e-01, -1.7369e-01, 1.1905e-01, -4.3712e-02, 1.2106e-02, -2.4159e-03, -1.5771e-03, 1.4232e-03),
    6: (-6.7808, -1.4487e-01, 2.4275e-01, -3.1731e-01, 2.7999e-01, -1.6376e-01, 5.5808e-02, -6.7453e-03, 1.0601e-03, -1.3383e-03),
    7: (2.0328, -1.9234e-01, 2.5354e-01, -3.859e-01, 4.5011e-01, -3.6139e-01, 1.5589e-01, -2.2925e-02, 1.3163e-03, -2.9922e-03),
    8: (-390.86, -5.0725e-02, 1.7089e-02, -3.2917e-02, 2.2824e-02, -1.6289e-02, 3.4769e-03, 6.2375e-05, 6.3225e-04, 2.9816e-04),
    9: (1.8144, -7.7173e-02, 5.0093e-02, -5.9973e-02, 2.7589e-02, 1.1511e-02, -1.5938e-02, 4.7363e-03, 8.8703e-05, -2.3203e-04),
    10: (-0.49123, 6.6116e-02, 2.3074e-04, -9.9475e-02, 1.3332e-01, -6.2312e-02, 1.1001e-02, -1.9016e-04, 6.3043e-05, -1.0348e-04),
    11: (-0.082795, 8.6451e-02, -9.3653e-02, 7.5985e-02, -3.6306e-02, 1.174e-02, -1.7948e-03, 5.3257e-05, -5.5241e-05, 1.8325e-05),
    12: (-16.475, 7.5616e-02, -1.1559e-01, 6.5455e-02, -2.8186e-02, 6.3426e-03, -4.7711e-04, 7.0704e-07, -5.7363e-07, -3.858e-07),
    13: (-25.137, 5.5594e-02, -4.2435e-02, 8.5788e-03, -5.6567e-04, 1.4588e-05, -3.114e-06, -2.498e-08, 1.3688e-08, 2.7462e-09),
    14: (0.44857, -2.1494e-01, 8.056e-02, -1.4767e-02, 1.4004e-03, -3.9188e-05, -4.2132e-06, 2.8405e-07, 3.4649e-09, -2.8711e-10),
    15: (-0.69985, -1.9262e-01, 8.0986e-02, -2.7516e-02, 6.1176e-03, -8.3001e-04, 6.5113e-05, -2.8345e-06, 7.6845e-08, -1.8182e-09),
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
