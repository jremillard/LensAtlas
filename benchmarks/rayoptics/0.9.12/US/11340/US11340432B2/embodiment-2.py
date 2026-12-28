"""US11340432B2/embodiment-2: miniature camera lens, 7 elements, 3.829 mm, f/1.66. RayOptics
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
EPD = 3.829 / 1.66
HALF_FIELD = 41.34

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.143, None),  # 1: stop
    (2.47, 0.333, (1.5467, 55.82)),
    (9.099, 0.025, None),
    (8.804, 0.46, (1.5464, 55.93)),
    (-12.062, 0.036, None),  # 5
    (3.132, 0.152, (1.9161, 21.2)),
    (2.216, 0.465, None),
    (-16.864, 0.714, (1.7667, 48.5)),
    (-2.931, 0.19, None),
    (-1.439, 0.306, (1.6417, 23.97)),  # 10
    (-2.104, 0.214, None),
    (2.326, 0.542, (1.5464, 55.93)),
    (2.84, 0.52, None),
    (4.677, 0.64, (1.5371, 55.69)),
    (1.736, 0.3, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.242, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.3461, -2.9488e-02, 7.7249e-03, -8.0998e-02, 8.6456e-02, -5.4963e-02, 2.1693e-02, -2.7122e-03, 3.02e-04, -4.0519e-04),
    3: (-209.64, -1.2696e-02, -6.0635e-03, -2.2748e-03, 5.6639e-04, 1.1781e-03, 1.2316e-03, 8.2447e-04, 1.737e-04, -4.5491e-04),
    4: (46.599, 9.6633e-03, 1.4375e-02, 9.5557e-03, -1.8753e-03, -5.0349e-03, -2.3859e-03, 1.2842e-03, 1.9546e-03, -6.3974e-04),
    5: (-854.29, -5.4522e-02, 1.2086e-01, -1.7405e-01, 1.1851e-01, -4.4038e-02, 1.2106e-02, -2.3377e-03, -1.5139e-03, 1.3812e-03),
    6: (-5.4928, -1.4234e-01, 2.4425e-01, -3.1633e-01, 2.8047e-01, -1.6349e-01, 5.6076e-02, -6.4947e-03, 1.1339e-03, -1.61e-03),
    7: (2.0236, -1.9457e-01, 2.5252e-01, -3.8588e-01, 4.5081e-01, -3.6061e-01, 1.5638e-01, -2.2758e-02, 1.3048e-03, -2.9666e-03),
    8: (-7.0066, -5.675e-02, 1.2497e-02, -3.4124e-02, 2.3046e-02, -1.5805e-02, 3.8422e-03, 1.4946e-04, 6.8027e-04, 4.7725e-04),
    9: (1.8302, -7.7244e-02, 4.9733e-02, -6.0155e-02, 2.7652e-02, 1.1631e-02, -1.586e-02, 4.7698e-03, 9.5992e-05, -2.3862e-04),
    10: (-0.51171, 6.8231e-02, 6.3359e-04, -9.9359e-02, 1.332e-01, -6.2414e-02, 1.0962e-02, -1.9125e-04, 7.5327e-05, -8.9959e-05),
    11: (-0.0070238, 8.5171e-02, -9.4194e-02, 7.5907e-02, -3.617e-02, 1.1823e-02, -1.7686e-03, 5.5897e-05, -5.7424e-05, 1.7038e-05),
    12: (-15.343, 7.1947e-02, -1.158e-01, 6.5333e-02, -2.8237e-02, 6.3254e-03, -4.8435e-04, 1.1005e-07, -2.3872e-07, -2.0033e-07),
    13: (-22.522, 5.3617e-02, -4.2261e-02, 8.6092e-03, -5.6228e-04, 1.4247e-05, -3.1879e-06, -3.108e-08, 1.3498e-08, 2.6697e-09),
    14: (0.5479, -2.1457e-01, 8.054e-02, -1.4781e-02, 1.3997e-03, -3.92e-05, -4.2106e-06, 2.8469e-07, 3.547e-09, -2.8582e-10),
    15: (-0.70008, -1.9163e-01, 8.0865e-02, -2.7526e-02, 6.1194e-03, -8.2993e-04, 6.5103e-05, -2.8361e-06, 7.6766e-08, -1.8037e-09),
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
