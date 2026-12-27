"""US11366291B2/embodiment-5: miniature camera lens, 3 elements, 1.8 mm, f/2.44. RayOptics 0.9.12.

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
EPD = 1.8 / 2.44
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.002, None),  # 1: stop
    (0.999, 0.417, (1.5444, 55.82)),
    (-3.8, 0.264, None),
    (-0.672, 0.162, (1.686, 31.05)),
    (-1.984, 0.209, None),  # 5
    (0.757, 0.737, (1.5444, 55.82)),
    (1.515, 0.3, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.149, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.024341, -3.03e-01, -1.2291e-01, -1.541e+01, -1.7898e+02, 7.5341e+03, -1.0218e+05, 6.9448e+05, -2.4292e+06, 3.4561e+06),
    3: (44.637, -7.7321e-01, -1.3284e+01, 3.2249e+02, -5.5719e+03, 6.0848e+04, -4.17e+05, 1.7448e+06, -4.0799e+06, 4.0806e+06),
    4: (0.46652, -1.8986e+00, -3.9518e+01, 1.4506e+03, -2.4204e+04, 2.5733e+05, -1.6877e+06, 6.5879e+06, -1.4071e+07, 1.2697e+07),
    5: (-4.7862, -3.3279e+00, -3.9897e+00, 4.0355e+02, -5.0006e+03, 3.5851e+04, -1.5297e+05, 3.7998e+05, -5.0711e+05, 2.8006e+05),
    6: (-8.9399, -1.4508e-01, -4.3986e+00, 2.6669e+01, -8.638e+01, 1.7683e+02, -2.3185e+02, 1.8764e+02, -8.5083e+01, 1.6496e+01),
    7: (-0.43118, 8.5454e-02, -2.2368e+00, 5.852e+00, -8.6285e+00, 7.918e+00, -4.5611e+00, 1.596e+00, -3.0902e-01, 2.5293e-02),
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
