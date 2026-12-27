"""US8331033B2/embodiment-4: miniature camera lens, 6 elements, 3.754 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.754 / 3.2
HALF_FIELD = 41.23755

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-39.6101, 0.55, (1.7432, 49.34)),  # 1
    (4.5728, 2.66967, None),
    (4.9091, 0.7619, (1.6298, 19.2)),
    (10.0889, 4.3591, None),
    (0.0, 0.0, None),  # 5: stop
    (2.1873, 1.1902, (1.53071, 55.67)),
    (-3.7832, 0.2, None),
    (-11.1657, 0.5, (1.63493, 23.89)),
    (2.6071, 0.2, None),
    (2.1724, 0.8988, (1.53071, 55.67)),  # 10
    (1.9094, 1.37792, None),
    (26.1549, 1.6156, (1.6298, 19.2)),
    (-10.6782, 0.8768, None),
    (0.0, 0.4, (1.51633, 64.14)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8
    1: (5.0, 3.4975e-05, -2.3811e-05, 8.2658e-07),
    2: (-2.6439, 2.7465e-03, -9.1294e-05, 9.0311e-07),
    3: (-5.0, 3.4545e-03, -8.4642e-04, 1.4317e-04),
    4: (-3.4334, -8.7302e-04, -5.1292e-04, 1.6361e-04),
    6: (-0.9847, 7.0798e-03, 1.1301e-03, 5.578e-04),
    7: (-3.3601, 3.3391e-02, -6.8196e-03, 3.6382e-04),
    8: (-5.0, 5.5362e-02, -1.3383e-02, -1.7622e-03),
    9: (-1.5074, 5.5295e-02, 1.2251e-02, -4.2562e-03),
    10: (-1.2769, -4.2206e-03, 9.8202e-03, -1.2616e-03),
    11: (-2.5874, 1.7247e-02, -6.5249e-03, 1.7292e-03),
    12: (-4.9984, -3.3826e-03, 8.6972e-04, -2.0514e-05),
    13: (4.6501, -2.9346e-03, 5.7926e-04, 2.9937e-05),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
