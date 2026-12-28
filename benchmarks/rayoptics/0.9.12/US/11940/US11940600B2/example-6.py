"""US11940600B2/example-6: wide-angle lens, 7 elements, 2 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 2 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 62.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.0932, 0.3462, (1.54, 55.9)),  # 1
    (10.7872, 0.2631, None),
    (1.7157, 0.3611, (1.64, 23.5)),
    (2.5236, 0.2064, None),
    (0.0, 0.024, None),  # 5: stop
    (2.8043, 0.6976, (1.55, 56.1)),
    (-2.1535, 0.0839, None),
    (-9.4889, 0.24, (1.67, 20.4)),
    (3.4066, 0.024, None),
    (7.7682, 0.2784, (1.55, 56.1)),  # 10
    (1408.407, 0.024, None),
    (24.3827, 0.6167, (1.55, 56.1)),
    (-1.4222, 0.1963, None),
    (1.0325, 0.4339, (1.54, 55.9)),
    (0.6614, 0.5289, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.5195, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-27.5657, 3.1024e-01, -3.6216e-01, 3.2253e-01, -2.0676e-01, 8.6709e-02, -2.1148e-02, 2.2493e-03, 0.0, 0.0),
    2: (-6.8069, 8.8762e-01, -1.2956e+00, 1.9462e+00, -2.3711e+00, 1.6803e+00, -8.0765e-01, 2.5747e-01, 0.0, 0.0),
    3: (1.7303, 1.9081e-01, -5.2936e-01, 1.2018e+00, -2.5406e+00, 3.1119e+00, -3.0957e+00, 2.0272e+00, 0.0, 0.0),
    4: (5.3277, 2.1034e-01, -4.8553e-01, 4.453e+00, -2.2348e+01, 6.6781e+01, -1.0852e+02, 8.2619e+01, 0.0, 0.0),
    6: (2.9617, 7.2992e-02, -6.4547e-01, 9.8682e+00, -9.806e+01, 5.7269e+02, -2.0267e+03, 4.1776e+03, -4.5383e+03, 1.9383e+03),
    7: (4.253, -3.9771e-01, -8.2368e-02, 5.549e+00, -4.7083e+01, 2.0364e+02, -5.2488e+02, 8.1922e+02, -7.1607e+02, 2.6719e+02),
    8: (39.2989, -8.6496e-01, 1.6898e+00, -5.9299e+00, 1.7681e+01, -4.4459e+01, 8.044e+01, -7.3818e+01, 1.4877e+01, 1.2576e+01),
    9: (-53.1769, -7.0335e-01, 3.1055e+00, -1.244e+01, 3.3226e+01, -5.5412e+01, 5.4715e+01, -2.681e+01, 2.3529e+00, 1.9082e+00),
    10: (-99.0, -3.5306e-01, 3.0566e+00, -1.5171e+01, 4.5234e+01, -8.4914e+01, 1.0131e+02, -7.4419e+01, 3.0699e+01, -5.4564e+00),
    11: (-99.0, -1.6431e-02, 9.7025e-01, -5.9717e+00, 1.8349e+01, -3.3239e+01, 3.6917e+01, -2.4808e+01, 9.3152e+00, -1.5115e+00),
    12: (46.3515, -4.5787e-02, 5.4324e-01, -3.674e+00, 1.2504e+01, -2.3761e+01, 2.6799e+01, -1.7912e+01, 6.5816e+00, -1.0301e+00),
    13: (-0.2149, -3.7462e-01, 1.8133e+00, -4.8661e+00, 9.0777e+00, -1.1041e+01, 8.6308e+00, -4.1454e+00, 1.1016e+00, -1.2294e-01),
    14: (-7.6486, -4.0112e-01, 5.1166e-01, -7.4008e-01, 8.5001e-01, -6.9935e-01, 3.6607e-01, -1.1173e-01, 1.8197e-02, -1.2652e-03),
    15: (-3.2466, -2.3136e-01, 2.3154e-01, -1.7612e-01, 9.4294e-02, -3.4965e-02, 8.7411e-03, -1.3985e-03, 1.2868e-04, -5.1619e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(table, start=first):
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
    return opm


def first_order(opm):
    return opm["analysis_results"]["parax_data"].fod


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


lens = build(ROWS, EPD, HALF_FIELD)
out = {"f": first_order(lens).efl}
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
