"""US12019213B2/embodiment-3: miniature camera lens, 8 elements, 8.735 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 8.735 / 2.4
HALF_FIELD = 20.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.593, None),  # 1: stop
    (2.91, 1.095, (1.5444, 55.82)),
    (-13.705, 0.1, None),
    (25.8, 0.322, (1.661, 20.53)),
    (-103.549, 0.07, None),  # 5
    (-15.715, 0.368, (1.5444, 55.82)),
    (-14.668, 0.1, None),
    (-4.047, 0.286, (1.64, 23.54)),
    (8.699, 0.11, None),
    (2.32, 0.725, (1.5661, 37.71)),  # 10
    (2.229, 1.547, None),
    (-12.638, 0.375, (1.5444, 55.82)),
    (-11.049, 0.353, None),
    (-8.818, 0.669, (1.661, 20.53)),
    (-5.166, 0.357, None),  # 15
    (4.807, 0.485, (1.5346, 55.69)),
    (2.876, 0.728, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.833, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.30771, -8.4731e-04, 3.8386e-04, -4.1442e-04, 1.8587e-04, -3.8779e-05, -8.385e-07, 2.7926e-06, -3.5999e-07, -1.1784e-10),
    3: (-57.69, 5.8343e-03, 3.4474e-04, -1.0649e-02, 1.7093e-02, -1.3385e-02, 6.2446e-03, -1.77e-03, 2.8401e-04, -1.9898e-05),
    4: (-99.0, 1.551e-02, -1.8218e-02, 6.176e-03, -2.7602e-05, 2.2034e-03, -3.2366e-03, 1.5817e-03, -3.3879e-04, 2.7083e-05),
    5: (-98.091, 2.9052e-02, -6.2623e-02, 7.4393e-02, -7.0028e-02, 5.3218e-02, -2.8637e-02, 9.6214e-03, -1.7775e-03, 1.371e-04),
    6: (-99.0, 9.2576e-03, -4.7629e-02, 8.2151e-02, -8.2431e-02, 5.3834e-02, -2.1867e-02, 5.1062e-03, -5.8076e-04, 1.9343e-05),
    7: (55.185, -4.0453e-02, 2.1513e-02, 1.2154e-02, -3.9473e-02, 4.1371e-02, -2.2272e-02, 6.2374e-03, -7.81e-04, 2.239e-05),
    8: (-14.485, 5.6251e-02, -4.1931e-02, 4.0765e-02, -5.4409e-02, 6.0296e-02, -4.097e-02, 1.5821e-02, -3.1774e-03, 2.5503e-04),
    9: (30.065, 2.8371e-02, 6.5098e-02, -1.24e-01, 1.3702e-01, -9.9942e-02, 5.0812e-02, -1.8751e-02, 4.7855e-03, -6.1634e-04),
    10: (-12.287, 2.2337e-02, 1.7736e-02, -3.8587e-02, 4.7882e-02, -3.9661e-02, 2.4314e-02, -1.0774e-02, 3.0111e-03, -3.8337e-04),
    11: (-7.3249, 6.555e-02, -4.5052e-02, 5.2178e-02, -5.9028e-02, 5.0277e-02, -2.5255e-02, 5.1382e-03, 7.4748e-04, -3.7233e-04),
    12: (43.123, 1.8265e-02, -3.3747e-02, 3.9881e-02, -3.3717e-02, 1.9647e-02, -7.6615e-03, 1.8957e-03, -2.6808e-04, 1.6588e-05),
    13: (8.5893, 4.5965e-02, -6.6703e-02, 5.8739e-02, -3.6089e-02, 1.5313e-02, -4.3645e-03, 7.8836e-04, -8.09e-05, 3.5731e-06),
    14: (-84.785, 4.2194e-02, -6.3394e-02, 4.3147e-02, -2.1344e-02, 7.4496e-03, -1.7966e-03, 2.8323e-04, -2.6145e-05, 1.0705e-06),
    15: (2.3084, 5.085e-02, -5.1999e-02, 3.0721e-02, -1.3115e-02, 3.9666e-03, -8.3075e-04, 1.1399e-04, -9.1416e-06, 3.2271e-07),
    16: (-13.568, -3.0303e-02, -4.8094e-03, 7.0666e-03, -2.6688e-03, 5.74e-04, -7.6201e-05, 6.164e-06, -2.791e-07, 5.429e-09),
    17: (-13.382, -2.3971e-02, -1.9232e-03, 3.2517e-03, -1.1695e-03, 2.3959e-04, -3.0861e-05, 2.4871e-06, -1.149e-07, 2.3136e-09),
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
