"""US9195031B2/example-9: miniature camera lens, 5 elements, 3.41 mm, f/2.24. RayOptics 0.9.12.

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
EPD = 3.41 / 2.24
HALF_FIELD = 39.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.185, None),  # 1: stop
    (1.5, 0.515, (1.544, 55.57)),
    (-26.135, 0.048, None),
    (10.0, 0.2, (1.635, 23.97)),
    (2.131, 0.314, None),  # 5
    (16.25, 0.437, (1.544, 55.57)),
    (-98.0, 0.333, None),
    (-3.064, 0.488, (1.544, 55.57)),
    (-0.976, 0.386, None),
    (95.749, 0.351, (1.535, 56.16)),  # 10
    (1.138, 0.25, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.647, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (0.3119, -1.405e-02, -8.208e-03, 7.288e-03, -1.384e-01, 3.279e-01, -4.183e-01),
    3: (0.0, -1.796e-01, 1.022e+00, -2.948e+00, 4.43e+00, -4.534e+00, 2.218e+00),
    4: (0.0, -3.154e-01, 1.597e+00, -4.241e+00, 6.242e+00, -6.28e+00, 3.27e+00),
    5: (-5.65, -9.742e-02, 7.114e-01, -1.372e+00, 1.611e+00, -1.353e+00, 6.675e-01),
    6: (0.0, -1.706e-01, 9.459e-02, -6.499e-02, 2.341e-01, -1.384e-01, 0.0),
    7: (0.0, -1.301e-01, 6.063e-02, -1.455e-01, 1.133e-01, 0.0, 0.0),
    8: (0.0, 4.946e-03, -1.076e-02, -5.601e-03, -2.889e-02, 1.873e-02, 0.0),
    9: (-3.306, -9.362e-02, 8.425e-02, -3.655e-02, 2.845e-02, -1.273e-02, 1.775e-03),
    10: (0.0, -1.456e-01, 3.393e-02, 6.7e-03, -3.665e-03, 5.251e-04, -2.553e-05),
    11: (-6.148, -1.121e-01, 4.744e-02, -1.622e-02, 3.475e-03, -4.245e-04, 2.249e-05),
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
