"""US8704937B2/example-5: miniature camera lens, 4 elements, 2.535 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 2.535 / 2.8
HALF_FIELD = 44.594

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.09, None),  # 1: stop
    (5.754, 0.747, (1.5447, 56.15)),
    (-1.527, 0.436, None),
    (-0.757, 0.23, (1.63469, 23.87)),
    (-2.241, 0.05, None),  # 5
    (443.703, 0.763, (1.5447, 56.15)),
    (-1.01, 0.05, None),
    (1.077, 0.454, (1.5447, 56.15)),
    (0.653, 1.313, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-21.291, -1.3657e-01, -1.4946e-02, -5.6401e-01, 4.4961e-01, 0.0, 0.0),
    3: (1.9894, -4.4463e-02, -1.1963e-01, 3.9552e-01, -1.6226e-01, 0.0, 0.0),
    4: (-4.7855, -7.2812e-01, 9.7632e-01, -3.4747e-02, -5.2775e-01, 2.0523e-01, 0.0),
    5: (-13.902, -2.1029e-01, 2.3853e-01, 7.8474e-03, -1.1178e-01, 3.4535e-02, 0.0),
    6: (90.0, -2.1125e-01, 3.535e-01, -3.5115e-01, 2.2789e-01, -6.652e-02, 0.0),
    7: (-2.0312, -1.2445e-01, 2.5404e-01, -3.0164e-01, 2.1973e-01, -5.7328e-02, 0.0),
    8: (-6.3305, -7.5624e-02, -3.9579e-02, 5.4165e-02, -2.8639e-02, 8.3856e-03, -1.2101e-03),
    9: (-2.8884, -1.4238e-01, 7.6812e-02, -3.172e-02, 8.8866e-03, -1.4672e-03, 9.843e-05),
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
