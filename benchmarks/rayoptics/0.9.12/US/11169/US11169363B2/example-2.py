"""US11169363B2/example-2: miniature camera lens, 7 elements, 4.09 mm, f/1.84. RayOptics 0.9.12.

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
EPD = 4.09 / 1.84
HALF_FIELD = 38.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8914, 0.23, (1.65, 21.54)),  # 1
    (1.472, 0.3341, None),
    (0.0, -0.3, None),  # 3: stop
    (1.7078, 0.6441, (1.544, 55.57)),
    (-23.0695, 0.0882, None),  # 5
    (6.4916, 0.23, (1.671, 19.24)),
    (3.8094, 0.5846, None),
    (7.4957, 0.24, (1.671, 19.24)),
    (7.6279, 0.2161, None),
    (-2.4626, 0.5945, (1.544, 55.57)),  # 10
    (-1.6431, 0.0296, None),
    (3.5532, 0.4551, (1.65, 21.54)),
    (3.9304, 0.4717, None),
    (2.8688, 0.389, (1.635, 23.97)),
    (1.4043, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.377, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.750671, -3.912995e-02, -2.612766e-02, 2.851548e-02, -3.451114e-02, 1.697232e-02, -2.79428e-03, 0.0),
    2: (-2.639549, -5.921848e-02, -3.634938e-02, 6.281154e-02, -5.662319e-02, 2.313664e-02, -3.580073e-03, 0.0),
    4: (-1.981018, -3.69759e-02, -4.716791e-03, 6.396635e-02, -4.043718e-02, 8.726069e-03, 0.0, 0.0),
    5: (-71.2483, -1.15174e-01, 1.720416e-01, -1.275162e-01, 4.763531e-02, -2.386024e-03, -1.723274e-03, 0.0),
    6: (-90.0, -1.365084e-01, 2.62076e-01, -1.991402e-01, 4.604655e-02, 2.276316e-02, -1.032304e-02, 0.0),
    7: (-39.97755, -1.094802e-02, 7.103608e-02, 2.406121e-02, -1.143001e-01, 9.110651e-02, -2.185041e-02, 0.0),
    8: (-4.462156, -1.526816e-01, 1.218295e-01, -2.552584e-01, 2.197867e-01, -9.469029e-02, 1.351945e-04, 9.849913e-03),
    9: (-6.729495, -1.369489e-01, 5.998043e-02, -5.736802e-02, -1.04125e-02, 3.692116e-02, -2.203984e-02, 5.156377e-03),
    10: (-3.797828, -9.536391e-02, 9.152542e-02, -9.40196e-02, 4.961492e-02, -8.481193e-03, 0.0, 0.0),
    11: (-0.6331515, -1.204918e-01, 2.39681e-01, -3.59125e-01, 3.105713e-01, -1.508265e-01, 3.90919e-02, -4.155029e-03),
    12: (-42.42392, 6.841911e-02, -1.19197e-01, 7.433897e-02, -2.532388e-02, 3.657082e-03, -9.968306e-05, -1.022505e-05),
    13: (-0.06548326, 4.710751e-03, -8.398765e-02, 6.253215e-02, -2.4777e-02, 5.317674e-03, -5.727238e-04, 2.403267e-05),
    14: (-0.1782668, -2.939513e-01, 1.151253e-01, -3.407465e-02, 8.8401e-03, -1.581511e-03, 1.557217e-04, -6.327736e-06),
    15: (-5.093506, -1.585272e-01, 7.590035e-02, -2.500785e-02, 5.419369e-03, -7.174275e-04, 5.179177e-05, -1.551165e-06),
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
# From surface 15, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[14:-1])
)
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
