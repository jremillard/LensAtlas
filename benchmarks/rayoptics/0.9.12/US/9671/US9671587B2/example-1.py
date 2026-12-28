"""US9671587B2/example-1: miniature camera lens, 4 elements, 4.12 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 4.12 / 1.9
HALF_FIELD = 35.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.402, None),  # 1: stop
    (1.644, 0.748, (1.544, 55.57)),
    (90.0, 0.052, None),
    (11.613, 0.215, (1.635, 23.91)),
    (2.517, 0.466, None),  # 5
    (0.0, 0.633, (1.535, 56.16)),
    (0.0, 0.323, None),
    (-8.155, 0.503, (1.544, 55.57)),
    (-1.308, 0.476, None),
    (-6.842, 0.397, (1.535, 56.16)),  # 10
    (1.697, 0.23, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.727, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.4117, -3.212e-03, -6.023e-03, -1.309e-02, 2.252e-03, 1.951e-02, -1.568e-02),
    3: (0.0, -1.135e-01, 3.552e-01, -6.586e-01, 8.274e-01, -6.098e-01, 1.774e-01),
    4: (0.0, -2.139e-01, 6.165e-01, -9.869e-01, 1.112e+00, -7.857e-01, 2.355e-01),
    5: (-2.373, -9.186e-02, 3.325e-01, -3.704e-01, 3.025e-01, -1.589e-01, 5.025e-02),
    6: (0.0, -1.293e-01, 2.269e-02, -6.079e-02, 5.781e-02, -2.733e-02, 0.0),
    7: (0.0, -9.599e-02, -2.196e-02, -1.083e-02, 5.841e-03, 0.0, 0.0),
    8: (0.0, 9.295e-03, -1.398e-02, -2.102e-02, 8.422e-03, -6.68e-05, 0.0),
    9: (-4.298, -5.197e-02, 5.262e-02, -2.682e-02, 6.45e-03, -3.728e-04, 0.0),
    10: (0.0, -8.398e-02, 1.24e-02, 3.929e-03, -9.315e-04, 4.98e-05, 0.0),
    11: (-8.721, -7.147e-02, 2.276e-02, -6.033e-03, 9.777e-04, -8.205e-05, 2.803e-06),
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
