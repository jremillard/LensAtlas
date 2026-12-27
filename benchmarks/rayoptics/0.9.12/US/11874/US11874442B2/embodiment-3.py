"""US11874442B2/embodiment-3: wide-angle lens, 5 elements, 1.965 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 1.965 / 2.22
HALF_FIELD = 61.08

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -1.117, None),  # 1: stop
    (-6.121, 0.295, (1.5444, 55.82)),
    (5.163, 0.782, None),
    (2.145, 0.624, (1.5444, 55.82)),
    (-3.081, 0.185, None),  # 5
    (5.526, 0.225, (1.67, 19.39)),
    (3.201, 0.187, None),
    (-4.516, 0.877, (1.5346, 55.69)),
    (-0.777, 0.087, None),
    (1.567, 0.416, (1.661, 20.53)),  # 10
    (0.654, 0.65, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.349, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (10.933, 5.6455e-01, -9.7658e-01, 1.7156e+00, -2.2541e+00, 2.126e+00, -1.3619e+00, 5.5188e-01, -1.2821e-01, 1.314e-02),
    3: (15.748, 8.8432e-01, -2.4582e+00, 1.1143e+01, -4.2338e+01, 1.1653e+02, -2.0815e+02, 2.3166e+02, -1.4715e+02, 4.0371e+01),
    4: (-14.613, 1.0254e-01, 4.0839e+00, -7.6995e+01, 7.554e+02, -4.5835e+03, 1.7538e+04, -4.1242e+04, 5.4318e+04, -3.0546e+04),
    5: (6.3638, -3.218e-01, 1.1547e+00, -9.2596e+00, 4.9957e+01, -1.8179e+02, 4.2108e+02, -6.1487e+02, 5.1427e+02, -1.8471e+02),
    6: (-82.252, -3.2714e-01, -1.8843e+00, 1.4858e+01, -6.5232e+01, 1.7425e+02, -2.84e+02, 2.6208e+02, -1.2074e+02, 2.1673e+01),
    7: (-1.6863, -9.1663e-02, -1.4636e+00, 9.1554e+00, -3.2193e+01, 7.1775e+01, -1.0166e+02, 8.817e+01, -4.2551e+01, 8.7328e+00),
    8: (-17.289, 2.6616e-01, -7.9402e-01, 2.333e+00, -4.5101e+00, 5.5147e+00, -4.2837e+00, 2.0561e+00, -5.5585e-01, 6.3992e-02),
    9: (-2.2238, 1.4839e-01, -5.205e-01, 8.825e-01, -7.583e-01, 3.8685e-01, -1.5571e-01, 7.2623e-02, -2.7218e-02, 4.3361e-03),
    10: (-2.4937, -2.6553e-01, -4.6691e-02, 4.0222e-01, -5.4748e-01, 4.0931e-01, -1.9602e-01, 5.9484e-02, -1.0181e-02, 7.3571e-04),
    11: (-3.5146, -2.3034e-01, 2.0808e-01, -1.3641e-01, 6.0198e-02, -1.7885e-02, 3.4399e-03, -3.9629e-04, 2.3101e-05, -4.0868e-07),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(
    osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD], is_wide_angle=True
)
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
