"""US11971525B2/embodiment-3: miniature camera lens, 8 elements, 6.149 mm, f/1.86. RayOptics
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
EPD = 6.149 / 1.86
HALF_FIELD = 23.695

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.846, None),  # 1: stop
    (1.849, 0.942, (1.5444, 55.82)),
    (36.432, 0.06, None),
    (48.902, 0.377, (1.5444, 55.82)),
    (-25.511, 0.041, None),  # 5
    (872985.222, 0.24, (1.6701, 19.39)),
    (2.361, 0.109, None),
    (1.665, 0.28, (1.64, 23.54)),
    (2.427, 0.221, None),
    (7.917, 0.24, (1.5444, 55.82)),  # 10
    (3.134, 0.462, None),
    (-207.625, 0.365, (1.6701, 19.39)),
    (-13.245, 0.604, None),
    (3.322, 0.24, (1.5444, 55.82)),
    (2.457, 0.457, None),  # 15
    (-178.99, 0.533, (1.5444, 55.82)),
    (9.818, 0.309, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.057049, -9.9554e-03, 2.8262e-03, 2.1789e-03, -7.9981e-03, 7.038e-03, -3.5516e-03, 1.0963e-03, -2.0855e-04, 1.6274e-05),
    3: (459.42, 1.9418e-02, 3.1455e-03, -6.3428e-04, -4.604e-04, -1.7926e-04, -2.4505e-05, 1.9048e-05, 4.7623e-08, 8.8584e-08),
    4: (665.47, 2.7723e-02, 9.3157e-04, -5.8659e-04, -6.2751e-05, 1.6536e-04, 6.4278e-05, -1.6768e-05, -4.1243e-07, 4.5565e-07),
    5: (-857.87, -3.1007e-02, 3.4406e-02, -1.8707e-02, 1.1216e-02, -7.6311e-03, 5.2316e-03, -2.2547e-03, 5.0713e-04, -4.9398e-05),
    6: (-675.79, -1.6973e-02, 3.1388e-02, -1.3235e-02, 1.2886e-02, -1.8295e-02, 1.5304e-02, -7.1725e-03, 1.7991e-03, -1.879e-04),
    7: (1.3087, -1.0597e-01, 7.8106e-02, -5.0579e-02, 5.8139e-02, -8.8326e-02, 8.0264e-02, -4.5513e-02, 1.4357e-02, -1.8305e-03),
    8: (-0.28725, -1.5378e-01, 3.0312e-02, 1.5717e-02, 1.475e-03, -1.0408e-01, 1.3609e-01, -7.5955e-02, 2.0702e-02, -2.3292e-03),
    9: (-16.768, 3.5495e-02, -3.7607e-02, -1.3955e-01, 7.6193e-01, -1.7179e+00, 2.3057e+00, -1.8412e+00, 8.2002e-01, -1.5658e-01),
    10: (-480.16, -1.0268e-01, 4.6657e-02, 3.1579e-01, -7.5278e-01, 1.2091e+00, -1.3811e+00, 1.0368e+00, -4.3297e-01, 7.3589e-02),
    11: (-41.762, -5.3259e-02, 1.8076e-01, -4.0144e-01, 1.1668e+00, -2.4723e+00, 3.4178e+00, -2.8981e+00, 1.3611e+00, -2.6869e-01),
    12: (1000.0, -1.0993e-01, -6.2912e-02, 2.577e-01, -6.736e-01, 1.0487e+00, -1.0457e+00, 6.6302e-01, -2.5368e-01, 4.6198e-02),
    13: (91.872, -9.8951e-02, 3.5037e-02, -9.0728e-02, 1.8024e-01, -2.4108e-01, 2.0022e-01, -9.7035e-02, 2.4147e-02, -2.0995e-03),
    14: (-49.049, -1.4903e-01, 2.2047e-03, 8.3626e-02, -2.7573e-01, 3.3229e-01, -2.0025e-01, 6.5945e-02, -1.1336e-02, 7.944e-04),
    15: (-23.487, -1.9184e-01, 1.9755e-01, -2.1658e-01, 1.0452e-01, -4.1995e-03, -1.5195e-02, 6.1297e-03, -1.0031e-03, 6.2262e-05),
    16: (290.06, -3.0618e-01, 4.2817e-01, -3.7311e-01, 2.0807e-01, -7.5645e-02, 1.8042e-02, -2.7519e-03, 2.4592e-04, -9.8671e-06),
    17: (17.18, -2.9004e-01, 3.2556e-01, -2.6791e-01, 1.5534e-01, -6.2192e-02, 1.6535e-02, -2.7641e-03, 2.6203e-04, -1.0721e-05),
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
