"""US11209662B2/example-3: camera lens, 8 elements, 23.733 mm, f/2.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 23.733 / 2.06
HALF_FIELD = 31.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (36.06454, 0.9, (1.51742, 52.43)),  # 1
    (26.94734, 6.94, None),
    (14.44034, 2.64, (1.72916, 54.68)),
    (59.00052, 0.8, None),
    (0.0, 6.17, None),  # 5: stop
    (-13.89352, 1.98, (1.92286, 18.9)),
    (249.99496, 0.16, None),
    (579.52958, 3.41, (2.001, 29.13)),
    (-15.7864, 0.2, None),
    (19.95846, 3.53, (1.7725, 49.46)),  # 10
    (44.67426, 2.87, None),
    (-9.01492, 2.42, (1.7725, 49.46)),
    (-6.90131, 2.12, None),
    (-10.93619, 1.1, (1.8061, 40.73)),
    (-641.79209, 0.5, None),  # 15
    (100.3941, 1.97, (2.001, 29.13)),
    (0.0, 2.3, None),
    (0.0, 1.3, (1.5168, 64.2)),
    (0.0, 2.278375, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    10: (-1.0, 9.3510881e-05, -2.1688433e-04, 1.3814513e-04, -4.494163e-05, 5.0813026e-06, 1.1793243e-06, -5.2477076e-07, 5.2146787e-08, 9.1991168e-09, -2.5773443e-09, 7.4178779e-11, 3.8123044e-11, -3.8657079e-12, -1.6649432e-13, 4.0494607e-14, -7.8859478e-16, -1.4101266e-16, 6.4702177e-18),
    11: (-1.0, 5.3711507e-04, -4.284227e-04, 1.4237459e-04, 4.0372016e-06, -1.1890304e-05, 1.615598e-06, 3.6143765e-07, -1.0656005e-07, -9.3570945e-10, 2.8375138e-09, -1.9166019e-10, -3.4455027e-11, 4.3848055e-12, 1.3860466e-13, -3.9595839e-14, 6.9738295e-16, 1.3039696e-16, -5.4922505e-18),
    12: (-1.0, 7.5281976e-04, -7.8473817e-05, 3.3319016e-05, 1.000814e-04, -1.8297029e-05, -3.5982063e-06, 1.1215332e-06, 2.3963244e-08, -3.0027977e-08, 1.1938263e-09, 4.2211798e-10, -3.0857993e-11, -3.1701611e-12, 3.1210346e-13, 1.1452799e-14, -1.4504417e-15, -1.3848427e-17, 2.4913455e-18),
    13: (-1.0, -1.7063725e-04, 1.510882e-03, -2.1228687e-04, 5.0360799e-05, 6.549259e-06, -5.5082588e-06, 3.2035554e-07, 1.9156939e-07, -2.3326861e-08, -3.149108e-09, 5.7306902e-10, 2.2294805e-11, -7.1940369e-12, 4.1449088e-14, 4.4016733e-14, -1.2708904e-15, -1.0957625e-16, 4.7782406e-18),
    14: (-0.1, -4.5764055e-04, 2.5349038e-03, 3.4567381e-04, -1.6846237e-04, -2.661599e-05, 8.1342148e-06, 1.0154495e-06, -2.6317819e-07, -2.2667307e-08, 5.5421729e-09, 3.0712242e-10, -7.4179073e-11, -2.5722617e-12, 6.1870346e-13, 1.1796559e-14, -2.8903593e-15, -2.4121127e-17, 5.8950021e-18),
    15: (-0.1, -1.3746659e-03, 1.977811e-03, 1.1675563e-04, -1.6454527e-04, 2.3084057e-06, 6.1812361e-06, -3.4676643e-07, -1.2771584e-07, 1.1152923e-08, 1.479808e-09, -1.779776e-10, -8.6214955e-12, 1.565637e-12, 9.7340667e-15, -7.2412889e-15, 1.3389623e-16, 1.3850913e-17, -4.7912373e-19),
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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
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
# From surface 17, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
