"""US11169363B2/example-1: miniature camera lens, 7 elements, 4.2 mm, f/1.67. RayOptics 0.9.12.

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
EPD = 4.2 / 1.67
HALF_FIELD = 39.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.8442, 0.22, (1.65, 21.54)),  # 1
    (1.4456, 0.3443, None),
    (0.0, -0.3, None),  # 3: stop
    (1.6917, 0.7293, (1.544, 55.57)),
    (-24.9877, 0.063, None),  # 5
    (7.756, 0.22, (1.671, 19.24)),
    (4.1526, 0.5819, None),
    (6.0081, 0.23, (1.671, 19.24)),
    (5.4895, 0.2533, None),
    (-2.5634, 0.5225, (1.544, 55.57)),  # 10
    (-1.6332, 0.0346, None),
    (3.522, 0.4069, (1.65, 21.54)),
    (3.8138, 0.4734, None),
    (2.9822, 0.3903, (1.544, 55.57)),
    (1.3432, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.4235, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-1.512462, -3.769311e-02, -2.687532e-02, 2.861735e-02, -3.444884e-02, 1.695425e-02, -2.772632e-03, 0.0),
    2: (-2.696217, -5.781236e-02, -3.46999e-02, 6.281952e-02, -5.661115e-02, 2.32939e-02, -3.501283e-03, 0.0),
    4: (-2.048987, -3.824467e-02, -6.472494e-03, 6.435331e-02, -3.985514e-02, 8.476109e-03, 0.0, 0.0),
    5: (-4.624037, -1.169641e-01, 1.737533e-01, -1.268222e-01, 4.679487e-02, -3.468526e-03, -1.418987e-03, 0.0),
    6: (-90.0, -1.371452e-01, 2.611253e-01, -1.985411e-01, 4.718071e-02, 2.332792e-02, -1.103517e-02, 0.0),
    7: (-27.92976, -1.524932e-02, 6.655095e-02, 2.683556e-02, -1.124636e-01, 9.130266e-02, -2.214362e-02, 0.0),
    8: (-20.24293, -1.600042e-01, 1.216079e-01, -2.538709e-01, 2.221389e-01, -9.405877e-02, 1.780846e-04, 9.655662e-03),
    9: (-8.770019, -1.376013e-01, 5.708366e-02, -5.833309e-02, -9.782013e-03, 3.75354e-02, -2.204011e-02, 4.736042e-03),
    10: (-7.116551, -9.003371e-02, 9.042171e-02, -9.573837e-02, 4.885178e-02, -8.413861e-03, 0.0, 0.0),
    11: (-0.6824937, -1.176524e-01, 2.414338e-01, -3.581478e-01, 3.111111e-01, -1.506804e-01, 3.907855e-02, -4.194083e-03),
    12: (-44.26343, 6.263895e-02, -1.179772e-01, 7.417268e-02, -2.543072e-02, 3.637693e-03, -9.475647e-05, -7.446268e-06),
    13: (-0.6432015, 3.669087e-03, -8.433131e-02, 6.250146e-02, -2.4777e-02, 5.31758e-03, -5.726322e-04, 2.40795e-05),
    14: (-0.1615848, -2.937693e-01, 1.151246e-01, -3.408168e-02, 8.8401e-03, -1.581898e-03, 1.557089e-04, -6.307818e-06),
    15: (-4.685195, -1.589045e-01, 7.584751e-02, -2.50093e-02, 5.419496e-03, -7.174241e-04, 5.177881e-05, -1.554817e-06),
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
