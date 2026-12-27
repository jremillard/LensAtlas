"""US11885935B2/embodiment-1: miniature camera lens, 8 elements, 6.062 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 6.062 / 2.4
HALF_FIELD = 22.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.546, None),  # 1: stop
    (1.691, 0.748, (1.5444, 55.82)),
    (8.397, 0.057, None),
    (5.974, 0.27, (1.5444, 55.82)),
    (58.3, 0.094, None),  # 5
    (21.605, 0.22, (1.64, 23.54)),
    (2.75, 0.405, None),
    (61.739, 0.452, (1.5444, 55.82)),
    (57.374, 0.435, None),
    (-10.157, 0.433, (1.64, 23.54)),  # 10
    (-8.634, 0.056, None),
    (-10.779, 0.559, (1.64, 23.54)),
    (-10.338, 0.722, None),
    (-11.337, 0.278, (1.5444, 55.82)),
    (4.174, 0.177, None),  # 15
    (-45.731, 0.519, (1.64, 23.54)),
    (-19.636, 0.18, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.248, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.11169, 4.8226e-03, -3.0912e-03, 1.0965e-02, -1.0868e-02, 5.1942e-03, 4.8237e-05, -5.6015e-04),
    3: (-12.768, -8.5451e-03, -4.4841e-03, -3.1062e-04, 2.3393e-04, 1.7073e-04, 1.0309e-04, 6.7331e-05),
    4: (-14.479, -8.2092e-03, -5.533e-03, -3.1216e-03, 8.6455e-04, 1.9252e-03, 1.2328e-03, 2.7231e-04),
    5: (-601.51, -2.5639e-02, 9.7559e-03, 2.0877e-01, -3.4405e-01, 2.2859e-01, -6.2344e-02, 8.2195e-03),
    6: (-394.44, -1.0291e-01, 2.0142e-01, 1.4277e-01, -5.5132e-01, 4.7806e-01, -1.6595e-01, 1.7445e-02),
    7: (-1.9031, -6.8235e-02, 2.9065e-01, -8.1224e-02, -1.1961e-01, 9.5952e-02, 2.2253e-03, -1.4617e-02),
    8: (938.78, -2.2758e-02, 8.3304e-02, 1.3326e-01, -2.2962e-01, 1.5065e-01, -4.2952e-02, 1.7817e-03),
    9: (1000.0, -2.946e-02, 6.4232e-02, 6.1753e-02, -1.3578e-01, 8.8436e-02, -1.7403e-02, -5.1795e-03),
    10: (-37.079, -5.4125e-02, 8.1926e-03, -1.7504e-02, -2.6188e-03, -1.9875e-03, -4.0823e-03, 2.3469e-03),
    11: (23.464, -5.6336e-03, -1.7563e-02, -5.0879e-04, -2.4103e-03, 4.4018e-04, 9.1435e-04, 2.7066e-04),
    12: (55.564, -2.7049e-02, 3.6312e-03, 7.6134e-05, 2.5796e-03, 7.3076e-04, 1.1989e-04, -2.7209e-04),
    13: (32.293, -4.1517e-02, 1.0618e-02, 3.9763e-03, -5.0758e-04, -5.386e-05, -1.1515e-05, -2.3495e-05),
    14: (-224.93, -1.703e-01, -2.2553e-02, 7.5458e-02, -3.5009e-02, 3.1339e-03, 1.5903e-03, -3.0334e-04),
    15: (0.97396, -1.7574e-01, 3.1976e-02, 3.2117e-02, -2.7315e-02, 8.8456e-03, -1.3812e-03, 8.7949e-05),
    16: (-999.33, -9.9526e-02, 9.5896e-02, -4.929e-02, 1.3961e-02, -2.3275e-03, 2.2447e-04, -9.7393e-06),
    17: (24.601, -8.4212e-02, 6.9707e-02, -3.1769e-02, 8.053e-03, -1.1753e-03, 9.1261e-05, -2.714e-06),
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
