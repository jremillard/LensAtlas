"""US8917457B2/example-1: miniature camera lens, 5 elements, 4.295 mm, f/2.45. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3  # not given in the patent
EPD = 4.295 / 2.45
HALF_FIELD = 34.454

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.512, 0.532, (1.5447, 56.15)),  # 1
    (-96.043, 0.14, None),
    (0.0, -0.033, None),  # 3: stop
    (3.548, 0.1, (1.632, 23.41)),
    (1.563, 0.95, None),  # 5
    (2.2, 0.2, (1.5447, 56.15)),
    (1.88, 0.229, None),
    (-16.896, 0.689, (1.54577, 44.11)),
    (-2.043, 0.667, None),
    (4.902, 0.35, (1.53048, 55.72)),  # 10
    (1.374, 0.512, None),
    (0.0, 0.145, (1.51633, 64.14)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.093784, -6.5748e-03, 1.0845e-02, -1.9588e-02, 1.1876e-02, 0.0, 0.0, 0.0),
    2: (-50.0, 6.7283e-02, -6.4351e-02, 5.07e-02, -1.5895e-02, 0.0, 0.0, 0.0),
    4: (-4.3891, 1.629e-02, 2.546e-02, -1.7945e-02, 6.0302e-03, -7.8364e-03, 0.0, 0.0),
    5: (-3.176, 5.9008e-02, 9.6928e-02, -4.8324e-02, -3.3744e-02, 6.7187e-02, 0.0, 0.0),
    6: (-7.7945, -6.6004e-02, -6.9701e-03, -5.303e-04, -2.191e-03, -1.0291e-04, 0.0, 0.0),
    7: (-6.0247, -4.0797e-02, -6.7097e-03, 9.1789e-04, 4.2384e-04, -3.2256e-04, 0.0, 0.0),
    8: (-1086.4, -1.0293e-02, 8.1179e-03, 2.6376e-03, -8.4786e-04, -4.794e-05, 0.0, 0.0),
    9: (-8.0551, -8.1475e-02, 5.5778e-02, -3.2822e-02, 1.6883e-02, -3.4128e-03, -3.8362e-05, 5.4534e-05),
    10: (-234.65, -1.8893e-01, 6.8964e-02, -9.2218e-03, -3.4737e-04, 1.2536e-04, 1.5752e-06, 0.0),
    11: (-8.8817, -8.8437e-02, 2.7893e-02, -7.0892e-03, 1.2512e-03, -1.4933e-04, 8.3337e-06, 0.0),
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
# From surface 11, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[10:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
