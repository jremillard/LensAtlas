"""US12032133B2/embodiment-1: miniature camera lens, 8 elements, 8.963 mm, f/2. RayOptics 0.9.12.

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
EPD = 8.963 / 2
HALF_FIELD = 21.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.776, None),  # 1: stop
    (3.242, 1.119, (1.5444, 55.82)),
    (24.254, 0.086, None),
    (-53.989, 0.27, (1.64, 23.54)),
    (40.589, 0.07, None),  # 5
    (4.282, 0.702, (1.5444, 55.82)),
    (8.544, 0.133, None),
    (30.122, 0.35, (1.661, 20.53)),
    (4.552, 0.624, None),
    (25.771, 0.75, (1.64, 23.54)),  # 10
    (-23.52, 0.853, None),
    (-9.724, 0.708, (1.661, 20.53)),
    (-8.983, 0.481, None),
    (-9.419, 0.505, (1.5444, 55.82)),
    (-5.691, 0.23, None),  # 15
    (-27.94, 0.636, (1.5444, 55.82)),
    (4.392, 0.779, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.849, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.44994, -2.4586e-05, -2.6466e-04, 2.9699e-04, -1.6537e-04, 4.2414e-05, -6.3642e-06, 5.5123e-07, -1.9455e-08, 1.4245e-10),
    3: (19.561, 8.7368e-03, -1.0088e-02, 6.0083e-03, -1.9816e-03, 4.0272e-04, -5.1833e-05, 3.9343e-06, -1.1935e-07, -1.5171e-09),
    4: (-1000.0, 2.6391e-02, -1.77e-02, 1.172e-02, -4.2907e-03, 9.7017e-04, -1.3085e-04, 9.3377e-06, -3.239e-07, 9.1007e-09),
    5: (367.21, 6.6906e-03, 2.9103e-03, 8.4843e-04, -7.384e-04, 2.2361e-04, -3.0919e-05, 2.0972e-06, -7.0322e-08, -2.344e-08),
    6: (-4.9052, -9.7358e-03, 1.5471e-02, -7.9998e-03, 2.6102e-03, -5.8396e-04, 8.6429e-05, -5.5953e-06, 1.9477e-07, -4.0227e-08),
    7: (-55.985, 1.0766e-02, -1.0562e-02, 4.3855e-03, -1.3254e-03, 3.2552e-04, -4.4615e-05, 1.4046e-06, 8.1553e-09, 8.6375e-08),
    8: (-1000.0, 1.1959e-02, -1.1343e-02, 9.1606e-03, -3.426e-03, 6.5221e-04, -3.8711e-05, -1.2582e-05, 2.2861e-06, -1.4258e-08),
    9: (0.24446, 5.1883e-03, -4.5544e-04, 5.6596e-03, -2.2869e-03, 3.5766e-04, 6.71e-05, -4.2896e-05, 4.8729e-06, 2.0872e-07),
    10: (108.64, -6.7616e-03, -1.7313e-03, 1.7666e-03, -1.0698e-03, 6.325e-04, -2.0022e-04, 3.4469e-05, -2.4137e-06, -2.6295e-08),
    11: (130.64, -5.2509e-03, -2.1686e-03, -7.4829e-04, 5.7735e-04, -2.0964e-04, 6.1125e-05, -1.062e-05, 6.1464e-07, 4.0868e-08),
    12: (22.362, -2.1761e-03, -1.6686e-03, -1.5105e-04, -1.5707e-03, 1.0747e-03, -3.2623e-04, 4.7375e-05, -1.7739e-06, -8.4684e-08),
    13: (-5.4009, -8.6251e-03, 2.7953e-03, -1.2709e-03, -3.5146e-04, 3.5435e-04, -1.0031e-04, 1.4677e-05, -1.3379e-06, 8.5699e-08),
    14: (9.0188, 1.9273e-03, -6.6195e-03, 4.4415e-03, -2.7184e-03, 9.7149e-04, -1.8604e-04, 1.7258e-05, -7.5152e-07, 3.3489e-08),
    15: (-59.65, 9.6232e-03, 3.5113e-03, -4.3038e-03, 1.4954e-03, -2.6993e-04, 2.6163e-05, -1.2896e-06, 3.3985e-08, -8.4701e-10),
    16: (82.784, -1.275e-02, 4.9154e-03, -1.5983e-03, 3.4953e-04, -4.7023e-05, 3.6329e-06, -1.2915e-07, 2.85e-09, -1.8617e-10),
    17: (-27.379, -2.2118e-02, 3.7711e-03, -7.7099e-04, 1.1743e-04, -1.231e-05, 7.5961e-07, -2.3566e-08, 1.2589e-09, -6.8569e-11),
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
