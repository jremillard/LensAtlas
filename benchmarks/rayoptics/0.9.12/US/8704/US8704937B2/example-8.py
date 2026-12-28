"""US8704937B2/example-8: miniature camera lens, 4 elements, 2.535 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 2.535 / 2.8
HALF_FIELD = 44.324

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.561, 0.421, (1.5447, 56.15)),  # 1
    (-4.752, -0.005, None),
    (0.0, 0.507, None),  # 3: stop
    (-4.145, 0.27, (1.63469, 23.87)),
    (2.805, 0.05, None),  # 5
    (8.315, 1.082, (1.5447, 56.15)),
    (-0.851, 0.05, None),
    (1.04, 0.4, (1.5447, 56.15)),
    (0.549, 1.3571, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (18.171, -1.3883e-01, -2.0287e-01, 1.1037e-01, -4.6731e-01, 0.0, 0.0),
    2: (-38.314, -1.839e-01, -2.5883e-01, 6.3256e-01, -9.4019e-01, 0.0, 0.0),
    4: (21.624, -6.0941e-01, 7.1699e-01, -6.2853e-01, -9.2867e-01, 1.2861e+00, 0.0),
    5: (-90.0, -3.2546e-01, 3.5043e-01, -2.0668e-01, -1.6468e-01, 1.4187e-01, 0.0),
    6: (-36.879, -1.3624e-01, 3.2628e-01, -3.6534e-01, 2.2437e-01, -5.2067e-02, 0.0),
    7: (-3.2944, -2.419e-01, 2.5809e-01, -2.691e-01, 1.8941e-01, -3.9948e-02, 0.0),
    8: (-3.7483, -1.453e-01, -1.4589e-02, 4.6366e-02, -2.3103e-02, 5.1407e-03, -4.0592e-04),
    9: (-2.5349, -1.6754e-01, 8.5564e-02, -3.194e-02, 7.8447e-03, -1.1504e-03, 7.2555e-05),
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
