"""US11262546B2/example-4: miniature camera lens, 7 elements, 4.32 mm, f/1.68. RayOptics 0.9.12.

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
EPD = 4.32 / 1.68
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.5, None),  # 1: stop
    (1.8065, 0.8491, (1.544, 55.57)),
    (3.2421, 0.0261, None),
    (3.317, 0.22, (1.635, 23.97)),
    (4.3717, 0.2277, None),  # 5
    (0.0, 0.1916, None),
    (166.7452, 0.4804, (1.544, 55.57)),
    (-2.3591, 0.0363, None),
    (-2.35, 0.2772, (1.661, 20.37)),
    (-19.0856, 0.2864, None),  # 10
    (5.9898, 0.3497, (1.661, 20.37)),
    (2.4671, 0.1234, None),
    (2.5287, 0.5173, (1.614, 25.58)),
    (-2.8414, 0.4126, None),
    (-2.5813, 0.3994, (1.584, 30.1)),  # 15
    (2.8295, 0.4, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.2613, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.8713574, 1.799885e-02, 6.323573e-03, 3.132314e-04, -6.012494e-03, 7.225464e-03, -2.845889e-03, 0.0),
    3: (5.187932, -2.002685e-01, 9.129184e-02, -4.320646e-02, 4.912646e-02, -4.271509e-02, 1.013785e-02, 0.0),
    4: (6.083215, -2.028143e-01, 7.899209e-02, 5.096319e-03, 1.817053e-02, -3.49394e-02, 1.052729e-02, 0.0),
    5: (-34.4422, 2.78448e-02, -6.085758e-03, -1.163409e-02, 1.270235e-01, -1.499087e-01, 6.0854e-02, 0.0),
    7: (0.0, -4.075504e-02, -3.584771e-04, 1.375507e-02, -8.052377e-02, 5.900914e-02, -1.505322e-02, 0.0),
    8: (2.387611, 2.855199e-01, -5.560832e-01, 7.8878e-01, -8.598284e-01, 5.183157e-01, -1.203122e-01, 0.0),
    9: (-7.790143, 2.078458e-01, -5.955869e-01, 8.858175e-01, -9.456142e-01, 5.905899e-01, -1.688144e-01, 1.330899e-02),
    10: (0.0, -1.883962e-02, -1.552552e-02, -5.606952e-02, 1.103371e-01, -7.565305e-02, 2.023766e-02, -1.195161e-03),
    11: (-0.2054055, -2.497532e-01, 2.607081e-01, -2.041775e-01, 1.440439e-02, 8.051068e-02, -4.502192e-02, 7.160001e-03),
    12: (-0.01831057, -4.331916e-01, 4.068323e-01, -4.098793e-01, 2.525492e-01, -8.287436e-02, 1.382136e-02, -9.471705e-04),
    13: (0.6118166, -1.461394e-01, 1.209365e-01, -1.371253e-01, 5.474855e-02, -8.801273e-03, 5.810112e-04, -2.823235e-05),
    14: (-29.43461, -2.759665e-03, 1.26027e-01, -1.396376e-01, 6.238795e-02, -1.413217e-02, 1.608719e-03, -7.304324e-05),
    15: (-17.66004, -2.353954e-01, 1.374028e-01, -3.186736e-02, 1.613419e-03, 6.082489e-04, -1.073754e-04, 5.240848e-06),
    16: (-2.522795, -1.919556e-01, 1.244629e-01, -5.390315e-02, 1.419125e-02, -2.173418e-03, 1.766214e-04, -5.861839e-06),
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
