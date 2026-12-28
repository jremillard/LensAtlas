"""US9354428B2/example-2: miniature camera lens, 6 elements, 3.01 mm, f/2.5. RayOptics 0.9.12.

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
EPD = 3.01 / 2.5
HALF_FIELD = 37.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.081, None),  # 1: stop
    (1.5943, 0.412, (1.544, 55.57)),
    (-5.6906, 0.06, None),
    (-10.6023, 0.261, (1.614, 25.58)),
    (-13.6178, 0.084, None),  # 5
    (-2.929, 0.19, (1.614, 25.58)),
    (6.8139, 0.161, None),
    (3.9851, 0.321, (1.544, 55.57)),
    (-4.6714, 0.341, None),
    (-1.2759, 0.334, (1.544, 55.57)),  # 10
    (-0.6115, 0.066, None),
    (-74.3815, 0.416, (1.535, 56.16)),
    (0.6866, 0.3, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.537, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-12.76, 3.106e-01, -9.217e-01, 1.653e+00, -3.141e+00, 1.427e+00, -6.872e-01),
    3: (0.0, -1.927e-01, -1.23e-01, -7.112e-01, 3.549e+00, -1.026e+01, 8.852e+00),
    4: (0.0, -9.717e-02, -7.448e-02, 1.374e+00, -9.45e+00, 2.066e+01, -1.709e+01),
    5: (0.0, -1.049e-01, -1.94e-01, 5.043e-01, -4.106e+00, 6.905e+00, -3.702e+00),
    6: (-40.65, -3.222e-01, 2.667e-02, 1.797e+00, -4.686e+00, 4.103e+00, 0.0),
    7: (70.01, -1.157e-01, -9.919e-03, 7.145e-01, -6.355e-01, -4.13e-02, 0.0),
    8: (14.69, -1.686e-01, 1.895e-01, -1.084e+00, 2.567e+00, -2.807e+00, 1.114e+00),
    9: (-1.05, -8.18e-02, 2.017e-02, 4.304e-02, 4.389e-02, 0.0, 0.0),
    10: (0.3782, 7.826e-02, 9.192e-02, 2.117e-02, 4.23e-02, 0.0, 0.0),
    11: (-3.845, -2.079e-01, 5.176e-01, -7.36e-01, 6.36e-01, -2.23e-01, 1.045e-02),
    12: (0.0, -8.998e-02, -1.059e-01, 4.358e-02, 8.555e-03, 9.935e-03, -5.867e-03),
    13: (-7.174, -1.38e-01, 7.649e-02, -4.315e-02, 1.518e-02, -2.963e-03, 2.386e-04),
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
