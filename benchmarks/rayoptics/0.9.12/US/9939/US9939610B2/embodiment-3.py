"""US9939610B2/embodiment-3: wide-angle lens, 5 elements, 1.938 mm, f/2.05. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 1.938 / 2.05
HALF_FIELD = 72.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 1.6, (1.5168, 64.2)),  # 1
    (6.3721, 0.59, None),
    (22.4715, 0.5, (1.5336, 56.2)),
    (1.3247, 1.21, None),
    (7.6728, 1.76, (1.84666, 23.8)),  # 5
    (-5.2725, 0.05, None),
    (0.0, 0.1, None),  # 7: stop
    (3.0898, 0.7, (1.6345, 23.9)),
    (0.8206, 2.97, (1.5336, 56.2)),
    (-2.2899, 2.4153, None),  # 10
    (0.0, 0.3, (1.5168, 64.1)),
    (0.0, 0.1, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    3: (-304.111, -1.23183e-02, 2.215e-04, 8.33625e-05, 2.36602e-05, -3.4864e-06),
    4: (-0.60794, -1.63001e-02, -1.06779e-02, 3.45789e-04, 8.85768e-04, -1.87582e-04),
    8: (-4.12479, -2.72077e-03, 9.08087e-03, -7.6353e-03, 2.37777e-03, 2.94662e-04),
    9: (-0.82836, -1.05662e-01, 3.02353e-02, -3.19613e-02, 2.51526e-02, -7.3338e-03),
    10: (-3.64838, -1.19424e-02, 3.94125e-03, 7.29866e-04, -5.04016e-04, 7.41959e-05),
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
