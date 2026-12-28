"""US11287609B2/embodiment-3: miniature camera lens, 7 elements, 4.695 mm, f/1.75. RayOptics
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
EPD = 4.695 / 1.75
HALF_FIELD = 40.105

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.236, None),  # 1: stop
    (3.045, 0.396, (1.7154, 53.94)),
    (4.532, 0.097, None),
    (2.442, 0.235, (1.5468, 55.81)),
    (3.369, 0.414, None),  # 5
    (7.363, 0.275, (2.1584, 50.73)),
    (5.49, 0.18, None),
    (12.357, 0.715, (1.5468, 55.81)),
    (3.793, 0.022, None),
    (5.028, 0.779, (1.6407, 23.82)),  # 10
    (2.786, 0.045, None),
    (1.631, 0.577, (1.5462, 55.82)),
    (-6.233, 1.349, None),
    (-17.44, 0.464, (1.5363, 55.69)),
    (2.441, 0.341, None),  # 15
    (0.0, 0.21, (1.5183, 64.17)),
    (0.0, 0.223, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.87989, -8.8252e-03, 7.4388e-04, 3.4033e-05, 8.7112e-04, -6.1601e-04, 2.2749e-04, 8.9797e-06),
    3: (-21.85, -3.2564e-02, 3.3934e-02, -1.6253e-02, 5.9417e-03, -1.1758e-03, 2.7302e-04, -1.9496e-05),
    4: (1.2755, -1.0406e-01, 5.6686e-02, -2.9244e-02, 1.0842e-02, -3.945e-03, 1.1992e-03, -2.1193e-04),
    5: (5.1433, -3.7302e-02, -3.2239e-02, 6.4988e-02, -8.9551e-02, 6.7268e-02, -2.75e-02, 4.6483e-03),
    6: (-68.793, -6.3127e-02, 6.6466e-02, -1.5046e-01, 1.646e-01, -1.0273e-01, 3.4608e-02, -4.5549e-03),
    7: (-40.383, -8.5858e-02, 1.0335e-01, -1.7913e-01, 1.6593e-01, -8.9821e-02, 2.7675e-02, -3.7152e-03),
    8: (-760.73, -5.9741e-02, 9.3236e-02, -1.0542e-01, 6.1939e-02, -1.6733e-02, 1.9336e-03, -2.0802e-04),
    9: (-2899.6, -1.3182e-01, 4.5614e-02, -2.8359e-02, 9.8895e-03, 5.5914e-04, -1.3384e-03, 2.7982e-04),
    10: (-6317.1, -7.4895e-02, -2.3389e-02, 3.7636e-02, -3.7546e-02, 1.7167e-02, -3.3523e-03, 2.7477e-04),
    11: (-14.237, -1.1862e-01, 5.1851e-02, 1.4726e-02, -2.9639e-02, 1.2877e-02, -2.364e-03, 1.6558e-04),
    12: (-9.9553, 1.5858e-03, -9.0918e-02, 8.3499e-02, -3.7998e-02, 8.7991e-03, -1.0074e-03, 4.8944e-05),
    13: (-4.7024, 7.1487e-02, -1.1549e-01, 7.1179e-02, -2.3158e-02, 4.2247e-03, -4.0504e-04, 1.5393e-05),
    14: (-7027.5, -1.5646e-01, 4.5723e-02, -4.5919e-03, -1.6392e-04, 7.7144e-05, -6.2595e-06, 1.6646e-07),
    15: (-4.8935, -9.6518e-02, 3.5756e-02, -7.7893e-03, 1.0539e-03, -8.6453e-05, 3.918e-06, -7.5003e-08),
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
