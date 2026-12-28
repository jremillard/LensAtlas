"""US11106016B2/embodiment-1: miniature camera lens, 6 elements, 3.675 mm, f/2. RayOptics 0.9.12.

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
EPD = 3.675 / 2
HALF_FIELD = 38.84

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.507, 0.212, (1.671, 19.243)),
    (1.181, 0.057, None),
    (1.583, 0.553, (1.545, 55.987)),
    (10.353, 0.148, None),  # 5
    (2.203, 0.24, (1.545, 55.987)),
    (3.195, 0.455, None),
    (-4.405, 0.363, (1.702, 41.239)),
    (-2.433, 0.315, None),
    (-0.722, 0.221, (1.717, 29.518)),  # 10
    (-1.072, 0.03, None),
    (1.482, 0.96, (1.535, 56.093)),
    (1.468, 0.836, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.1, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.95521, -1.0863e-01, 2.8614e-02, -6.6394e-02, -2.8603e-02, 1.0136e-02, 1.5013e-01, -1.1288e-01),
    3: (-1.6188, -1.1625e-01, 2.031e-01, -2.7121e-01, -2.2981e-01, 3.0361e-01, 3.5869e-01, -3.6125e-01),
    4: (1.0656, -1.1879e-01, 1.9044e-01, -1.9476e-01, -2.5553e-01, 1.3971e-01, 4.2793e-01, -3.1301e-01),
    5: (-47.622, -1.6595e-01, 1.2805e-01, -7.5443e-02, 6.2053e-02, -2.3401e-02, -1.6159e-01, 1.7836e-01),
    6: (-0.87045, -1.759e-01, -9.9949e-03, -2.1945e-02, 9.8494e-02, -4.8524e-02, -2.6927e-01, 2.456e-01),
    7: (2.5308, -7.6362e-02, -1.0638e-01, -1.0039e-02, 1.0704e-01, -1.1209e-01, -8.901e-02, 9.993e-02),
    8: (0.0, -1.2922e-01, 1.0533e-02, -6.7227e-02, -1.3033e-02, 2.7271e-02, 3.2523e-03, 1.3562e-02),
    9: (3.5176, -1.0972e-01, 1.9513e-02, 1.5311e-02, -2.1327e-02, 3.1528e-03, 1.0807e-02, 1.7189e-02),
    10: (-4.4721, -1.0156e-01, -1.0858e-02, -3.4794e-02, 6.0099e-03, 1.4096e-02, -4.7001e-03, -2.3978e-03),
    11: (-5.5255, -2.3398e-03, -2.8727e-02, 5.6905e-03, 9.199e-04, 8.4896e-04, 3.4376e-04, -1.6e-04),
    12: (-12.946, -1.0348e-01, 1.9459e-02, 1.6091e-05, -2.0197e-05, -2.6931e-05, -2.1098e-05, 4.4225e-06),
    13: (-6.2998, -4.2627e-02, 8.6175e-03, -1.5092e-03, 1.2456e-04, -2.9954e-06, -4.5418e-07, 8.3696e-09),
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
