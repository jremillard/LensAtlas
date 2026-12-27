"""US12105256B2/embodiment-1: miniature camera lens, 9 elements, 7.975 mm, f/1.95. RayOptics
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
EPD = 7.975 / 1.95
HALF_FIELD = 44.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.519, None),  # 1: stop
    (3.415, 0.539, (1.545, 55.81)),
    (5.28, 0.409, None),
    (11.983, 0.289, (1.67, 19.39)),
    (7.438, 0.069, None),  # 5
    (8.47, 0.643, (1.545, 55.81)),
    (-13.874, 0.048, None),
    (8.706, 0.344, (1.5444, 55.82)),
    (11.992, 0.112, None),
    (10.01, 0.221, (1.661, 20.53)),  # 10
    (6.897, 0.942, None),
    (12.808, 0.542, (1.661, 20.53)),
    (9.241, 0.506, None),
    (6.176, 0.599, (1.661, 20.53)),
    (5.144, 0.471, None),  # 15
    (4.344, 1.252, (1.545, 55.81)),
    (8.678, 0.83, None),
    (53.268, 0.593, (1.545, 55.81)),
    (4.259, 0.375, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.613, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.023604, -2.3424e-03, -2.8686e-04, -2.8633e-04, 9.0803e-06, 6.4004e-05, -4.7258e-05, 1.4338e-05, -2.1477e-06, 1.2726e-07),
    3: (-7.8104, 2.4012e-03, -1.1263e-03, -1.022e-03, 1.0771e-03, -6.5338e-04, 2.2983e-04, -4.6981e-05, 5.1253e-06, -2.2769e-07),
    4: (11.368, -1.6958e-02, -7.191e-04, 1.2868e-04, 5.3949e-04, -4.7023e-04, 1.9607e-04, -4.5309e-05, 5.5996e-06, -2.8777e-07),
    5: (-68.969, 3.2723e-03, -1.2895e-02, 7.0244e-03, -1.6167e-03, -9.6735e-05, 9.4765e-05, -3.4713e-06, -2.7904e-06, 2.9714e-07),
    6: (-14.916, -9.9896e-03, -1.8068e-03, -1.8891e-04, 2.1848e-03, -1.3887e-03, 3.2178e-04, -1.1633e-05, -5.6202e-06, 5.783e-07),
    7: (37.876, -5.0338e-02, 3.9022e-02, -2.2304e-02, 9.1784e-03, -2.5461e-03, 4.2516e-04, -3.0765e-05, -9.6024e-07, 2.0574e-07),
    8: (-51.003, -2.0751e-02, 2.0973e-02, -1.0508e-02, 2.6653e-03, -3.4933e-04, -1.1247e-05, 1.5311e-05, -2.7071e-06, 1.6909e-07),
    9: (-4.8972, 2.1215e-02, -2.2904e-02, 1.4594e-02, -6.8227e-03, 1.8079e-03, -2.3935e-04, 8.5009e-06, 1.2391e-06, -1.0171e-07),
    10: (14.709, -4.4985e-03, 1.766e-03, -2.2068e-03, 3.1687e-03, -1.9924e-03, 6.8025e-04, -1.3382e-04, 1.4301e-05, -6.483e-07),
    11: (6.9017, -1.3293e-02, 7.2562e-03, -3.5416e-03, 2.075e-03, -7.4534e-04, 1.5143e-04, -1.7945e-05, 1.186e-06, -3.6924e-08),
    12: (-70.281, -7.279e-03, 3.0571e-04, -1.0508e-03, 8.091e-04, -3.5454e-04, 9.2503e-05, -1.4895e-05, 1.3771e-06, -5.7197e-08),
    13: (-48.84, -6.1832e-03, 9.0192e-04, -1.4657e-03, 7.7701e-04, -2.3164e-04, 4.1605e-05, -4.528e-06, 2.7636e-07, -7.2407e-09),
    14: (-42.477, 2.7038e-03, 3.1755e-04, -9.5947e-04, 3.3088e-04, -7.6056e-05, 1.2133e-05, -1.2519e-06, 7.1985e-08, -1.7031e-09),
    15: (-35.14, -2.2041e-03, 5.3373e-04, -9.6864e-05, -6.1465e-05, 2.114e-05, -2.9889e-06, 2.2381e-07, -8.7283e-09, 1.399e-10),
    16: (-18.454, 4.0306e-03, -5.3915e-03, 1.1979e-03, -1.7871e-04, 1.6509e-05, -9.0198e-07, 2.8599e-08, -4.8925e-10, 3.5053e-12),
    17: (-0.5531, 7.7268e-03, -4.6516e-03, 7.7335e-04, -8.0614e-05, 5.2795e-06, -2.1051e-07, 4.9209e-09, -6.1681e-11, 3.1891e-13),
    18: (-98.759, -1.7832e-02, 1.0501e-03, -1.9717e-06, -2.1122e-06, 1.0252e-07, -2.4093e-09, 3.1514e-11, -2.1997e-13, 6.4122e-16),
    19: (-11.609, -1.1136e-02, 1.1896e-04, 7.0113e-05, -6.022e-06, 2.3267e-07, -4.9007e-09, 5.7479e-11, -3.4993e-13, 8.5666e-16),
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
