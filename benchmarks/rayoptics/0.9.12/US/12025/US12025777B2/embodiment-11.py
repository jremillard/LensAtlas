"""US12025777B2/embodiment-11: miniature camera lens, 8 elements, 6.34 mm, f/1.72. RayOptics
0.9.12.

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
EPD = 6.34 / 1.72
HALF_FIELD = 43.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (31.425, 0.493, (1.545, 56.1)),  # 1
    (10.656, 0.3, None),
    (3.423, 1.127, (1.545, 56.1)),
    (-52.34, -0.04, None),
    (0.0, 0.1, None),  # 5: stop
    (4.029, 0.3, (1.69, 17.5)),
    (2.957, 0.615, None),
    (10.225, 0.4, (1.669, 19.5)),
    (6.617, 0.086, None),
    (10.41, 0.815, (1.544, 56)),  # 10
    (-15.689, 0.779, None),
    (-25.259, 0.545, (1.562, 44.6)),
    (-26.316, 0.05, None),
    (3.179, 0.704, (1.544, 56)),
    (4.717, 1.32, None),  # 15
    (3.46, 0.469, (1.534, 56)),
    (1.761, 0.66, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.234, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-1.0, -5.1909e-03, 1.2406e-03, -4.6287e-05, -1.125e-05, 2.0284e-06, -1.5304e-07, 4.27e-09, 0.0, 0.0),
    2: (-34.793, -5.3106e-03, 2.4258e-03, -1.5874e-04, -1.6307e-06, 1.6273e-06, 7.8171e-08, -1.9788e-08, 0.0, 0.0),
    3: (-0.17888, -3.4516e-03, 7.744e-04, -1.5945e-04, 3.5405e-05, -4.8246e-06, 3.0079e-07, 0.0, 0.0, 0.0),
    4: (49.771, 5.0314e-04, -3.4591e-03, 1.8261e-03, -5.3413e-04, 7.7487e-05, -1.9774e-06, -4.9123e-07, 0.0, 0.0),
    6: (-16.165, 1.0118e-02, -8.0109e-03, 3.5863e-03, -7.4941e-04, 6.3569e-05, -9.6424e-07, 0.0, 0.0, 0.0),
    7: (-5.5348, 3.6038e-03, 6.1151e-05, 1.783e-04, 1.9536e-04, -8.3589e-05, 1.0951e-05, -3.0341e-07, 0.0, 0.0),
    8: (-16.449, -1.4425e-02, 4.2798e-03, -2.3002e-03, 6.9679e-04, -9.893e-05, 6.0633e-06, 0.0, 0.0, 0.0),
    9: (-8.0189, -1.8211e-02, 4.6882e-03, -1.2483e-03, 1.0039e-04, 1.9729e-05, -2.4178e-06, 0.0, 0.0, 0.0),
    10: (-35.588, -5.5228e-03, 6.7694e-04, 6.3147e-04, -3.0538e-04, 5.054e-05, -2.7748e-06, 0.0, 0.0, 0.0),
    11: (-76.501, -4.9795e-03, -1.2645e-03, 4.9454e-04, -6.1799e-05, 1.0585e-05, -3.3877e-06, 3.1367e-07, 0.0, 0.0),
    12: (50.0, 1.1241e-02, -5.4345e-03, 1.0064e-03, -1.8121e-04, 1.6143e-05, 4.0776e-08, -8.8041e-08, 0.0, 0.0),
    13: (-1.0, -1.6407e-02, 1.8272e-03, 4.8939e-04, -5.3512e-04, 1.6004e-04, -2.4553e-05, 1.9683e-06, -6.4203e-08, 0.0),
    14: (-6.398, 2.2179e-03, -4.8794e-03, 1.226e-03, -3.859e-04, 8.3639e-05, -1.0413e-05, 6.7788e-07, -1.7698e-08, 0.0),
    15: (-0.16827, 1.5106e-02, -8.2135e-03, 1.4315e-03, -1.4733e-04, 9.5956e-06, -3.8854e-07, 8.8946e-09, -8.7639e-11, 0.0),
    16: (-21.651, -4.6976e-02, 6.7575e-03, -4.2381e-04, 9.7608e-06, 2.8656e-07, -2.4196e-08, 5.903e-10, -5.2123e-12, 0.0),
    17: (-5.3662, -2.7393e-02, 5.5455e-03, -8.566e-04, 9.6486e-05, -7.6654e-06, 4.0081e-07, -1.2807e-08, 2.2473e-10, -1.6543e-12),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
