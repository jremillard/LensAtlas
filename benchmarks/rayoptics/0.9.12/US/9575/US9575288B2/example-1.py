"""US9575288B2/example-1: miniature camera lens, 5 elements, 2.87 mm, f/2.43. RayOptics 0.9.12.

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
EPD = 2.87 / 2.43
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.12, None),  # 1: stop
    (1.194, 0.407, (1.544, 55.57)),
    (-6.81, 0.025, None),
    (93.011, 0.23, (1.635, 23.97)),
    (1.871, 0.245, None),  # 5
    (6.326, 0.299, (1.544, 55.57)),
    (7.112, 0.259, None),
    (-15.208, 0.391, (1.544, 55.57)),
    (-1.18, 0.293, None),
    (-25.466, 0.307, (1.535, 56.16)),  # 10
    (1.083, 0.13, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.552, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.874e-02, -1.916e-01, 5.894e-01, -1.646e+00, 0.0, 0.0, 0.0),
    3: (0.0, 1.756e-01, -3.582e-01, -9.637e-01, 1.218e+00, 0.0, 0.0, 0.0),
    4: (0.0, 1.767e-01, 2.466e-01, -2.274e+00, 3.332e+00, 0.0, 0.0, 0.0),
    5: (5.002, -7.087e-02, 3.872e-01, -7.482e-01, 3.652e-01, 0.0, 0.0, 0.0),
    6: (0.0, -3.749e-01, 2.033e-01, 3.965e-01, 0.0, 0.0, 0.0, 0.0),
    7: (0.0, -4.213e-01, 1.708e-01, -4.162e-01, 8.669e-01, -5.005e-02, 0.0, 0.0),
    8: (0.0, 9.612e-02, -2.777e-01, -3.864e-02, 0.0, 0.0, 0.0, 0.0),
    9: (-7.504, 3.88e-03, 3.753e-01, -6.196e-01, 3.683e-01, -8.31e-02, 0.0, 0.0),
    10: (26.44, -3.392e-01, 2.261e-01, -6.696e-02, 8.6e-03, 0.0, 0.0, 0.0),
    11: (-7.8, -2.245e-01, 1.474e-01, -7.869e-02, 2.247e-02, -3.352e-03, 1.549e-04, 2.749e-05),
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
