"""US10409040B2/embodiment-1: miniature camera lens, 6 elements, 3.8 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 3.8 / 2.1
HALF_FIELD = 38.22

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.784, 0.24, (1.6355, 23.97)),
    (1.947, 0.048, None),
    (1.894, 0.514, (1.5935, 67)),
    (-17.449, 0.685, None),  # 5
    (-11.354, 0.482, (1.651, 21.51)),
    (6.132, 0.207, None),
    (-2.517, 0.483, (1.713, 53.94)),
    (-1.501, 0.035, None),
    (3.591, 0.378, (1.5352, 56.09)),  # 10
    (11.035, 0.9, None),
    (-3.412, 0.24, (1.5352, 56.09)),
    (3.817, 0.172, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-21.759, -1.7538e-02, -6.1263e-02, -3.2545e-02, 7.3643e-02, 2.8112e-02, -1.0927e-01, 5.6196e-02),
    3: (-12.721, -8.221e-02, -1.0484e-02, -3.029e-02, 9.5054e-02, -5.9283e-02, -1.443e-02, 2.0418e-02),
    4: (-8.4865, 1.8393e-02, 4.7572e-02, -1.52e-02, 1.632e-02, -1.3759e-02, 1.9541e-03, 1.1315e-03),
    5: (0.0, -1.6084e-02, 3.0992e-02, -4.8639e-03, -1.4276e-02, 1.9829e-02, -1.6693e-02, 4.4913e-03),
    6: (0.0, -1.8343e-01, 4.5216e-03, 5.4096e-02, -8.5606e-02, 1.1488e-03, 7.6788e-02, -4.1816e-02),
    7: (0.0, -1.5321e-01, 4.8501e-02, -1.6788e-02, 6.574e-03, 2.3141e-03, -2.082e-03, 3.3761e-04),
    8: (1.875, 2.6376e-02, 3.2749e-03, 2.1041e-02, 7.7683e-04, -2.9904e-03, -5.4233e-04, 4.6415e-04),
    9: (-2.8606, -6.0706e-02, 2.06e-02, 9.7415e-03, -1.7873e-03, -1.4872e-04, 3.1143e-04, -1.6361e-04),
    10: (0.0, -1.4318e-02, 1.0526e-03, -8.1482e-04, -1.3633e-04, 4.6664e-05, 9.289e-06, -5.5436e-06),
    11: (0.0, -8.7765e-03, 5.7475e-03, -8.7856e-04, -1.4301e-06, -2.7698e-05, -3.9416e-06, 1.0071e-06),
    12: (-0.16581, -4.75e-02, 1.0982e-02, 6.9933e-04, -1.7493e-04, -2.8324e-05, -2.0005e-06, 1.242e-06),
    13: (-19.737, -3.8297e-02, 7.459e-03, -5.6031e-04, -3.991e-05, 9.5031e-08, 5.2721e-07, 1.5604e-08),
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
