"""US8917457B2/example-4: miniature camera lens, 5 elements, 4.089 mm, f/2.41. RayOptics 0.9.12.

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
EPD = 4.089 / 2.41
HALF_FIELD = 35.804

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.95, 0.535, (1.5447, 56.15)),  # 1
    (-38.523, 0.0, None),
    (0.0, 0.1, None),  # 3: stop
    (2.499, 0.23, (1.632, 23.41)),
    (1.392, 0.726, None),  # 5
    (2.405, 0.396, (1.5447, 56.15)),
    (2.468, 0.408, None),
    (-5.418, 0.645, (1.5447, 56.15)),
    (-1.76, 0.25, None),
    (1.536, 0.474, (1.53048, 55.72)),  # 10
    (0.919, 0.735, None),
    (0.0, 0.3, (1.51633, 64.14)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.30243, -2.8002e-03, -2.9517e-02, 3.4971e-02, -3.3248e-02, 0.0, 0.0, 0.0),
    2: (-14.013, -5.523e-02, 1.4702e-01, -1.9517e-01, 7.1396e-02, 0.0, 0.0, 0.0),
    4: (-20.622, -2.7472e-02, 1.9885e-01, -2.376e-01, 1.0061e-01, -6.8691e-03, 0.0, 0.0),
    5: (-5.642, 5.8302e-02, 8.4456e-02, -5.0109e-02, -5.3197e-02, 4.9364e-02, 0.0, 0.0),
    6: (-6.2762, -3.1708e-02, 6.187e-03, -1.4411e-04, -5.3252e-04, -1.6564e-04, 0.0, 0.0),
    7: (-4.8687, -2.513e-02, -1.0666e-02, 1.0673e-02, -5.8414e-03, 9.5948e-04, 0.0, 0.0),
    8: (-200.0, -5.3315e-02, 3.8504e-02, -1.7963e-02, 4.1318e-03, -2.6521e-04, 0.0, 0.0),
    9: (-1.7424, -3.7902e-02, 3.6037e-02, -1.7731e-02, 1.0871e-02, -2.6589e-03, 1.478e-05, 4.5854e-05),
    10: (-10.849, -1.5806e-01, 6.4023e-02, -1.0627e-02, 3.6323e-04, 8.9482e-05, -7.2474e-06, 0.0),
    11: (-4.3003, -9.5804e-02, 3.6222e-02, -1.0191e-02, 1.8946e-03, -2.0474e-04, 9.4721e-06, 0.0),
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
