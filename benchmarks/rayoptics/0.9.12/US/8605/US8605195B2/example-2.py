"""US8605195B2/example-2: miniature camera lens, 4 elements, 4.891 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 4.891 / 2.8
HALF_FIELD = 35.7

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.954, 0.66, (1.5447, 56.2)),  # 1
    (-11.137, -0.014, None),
    (0.0, 0.145, None),  # 3: stop
    (-17.768, 0.495, (1.632, 23.4)),
    (4.31, 0.893, None),  # 5
    (-4.507, 1.253, (1.5447, 56.2)),
    (-1.325, 0.454, None),
    (-5.629, 0.5, (1.5447, 56.2)),
    (1.87, 0.669, None),
    (0.0, 0.145, (1.5163, 64.1)),  # 10
    (0.0, 0.522424, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.41447, 8.2113e-04, -1.7183e-02, 1.7099e-02, -1.5795e-02, 0.0, 0.0),
    2: (-16.345, 3.1074e-02, -2.9083e-02, -1.2385e-02, 5.1158e-03, 0.0, 0.0),
    4: (50.0, 9.3526e-02, -5.0897e-02, -1.9591e-04, 2.5374e-02, -1.3008e-02, 0.0),
    5: (-1.0094, 8.4431e-02, 2.3185e-04, -3.3866e-02, 4.8761e-02, -1.7606e-02, 0.0),
    6: (-17.117, -4.0153e-02, -2.4438e-02, 2.8161e-02, -1.5547e-02, 3.7649e-03, 0.0),
    7: (-4.3889, -1.0654e-01, 5.3838e-02, -2.7179e-02, 8.5696e-03, -9.6812e-04, 0.0),
    8: (-39.177, -9.4171e-02, 2.5603e-02, -9.4067e-04, -4.8672e-04, 7.2963e-05, -3.2021e-06),
    9: (-10.009, -4.7981e-02, 1.1779e-02, -2.0554e-03, 2.1393e-04, -1.1453e-05, 2.3577e-07),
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
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
