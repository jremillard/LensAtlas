"""US12158566B2/embodiment-3: miniature camera lens, 9 elements, 9.04 mm, f/1.71. RayOptics 0.9.12.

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
EPD = 9.04 / 1.71
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.977, None),  # 1: stop
    (4.118, 1.149, (1.544, 55.9)),
    (19.221, 0.181, None),
    (5.441, 0.317, (1.634, 23.8)),
    (3.692, 0.726, None),  # 5
    (14.129, 0.3, (1.566, 37.4)),
    (8.372, 0.089, None),
    (8.385, 0.403, (1.566, 37.4)),
    (7.961, 0.081, None),
    (7.82, 1.169, (1.544, 55.9)),  # 10
    (42.691, 0.452, None),
    (16.649, 0.51, (1.544, 55.9)),
    (-65.979, 0.719, None),
    (-5.536, 0.476, (1.686, 18.4)),
    (-6.543, 0.078, None),  # 15
    (5.976, 1.0, (1.544, 55.9)),
    (11.87, -0.9, None),
    (0.0, 1.85, None),
    (11.94, 1.0, (1.566, 37.4)),
    (3.57, 1.0, None),  # 20
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.597, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.158, 8.4772e-05, -9.0506e-05, 4.0431e-05, -8.115e-06, 8.8096e-07, -2.9961e-08, 0.0),
    3: (-4.3202, -6.8635e-03, 2.3932e-03, -4.6439e-04, 5.2957e-05, -2.9034e-06, 4.0545e-08, 0.0),
    4: (-20.908, -9.0266e-03, 2.7866e-03, -4.7012e-04, 5.2455e-05, -3.3733e-06, 6.235e-08, 0.0),
    5: (-10.764, 6.97e-03, -1.3581e-03, 4.77e-04, -7.4364e-05, 6.0236e-06, -1.7112e-07, 0.0),
    6: (-5.2623, -6.2481e-04, -1.2222e-04, 1.7302e-05, -7.6704e-06, 5.5763e-07, -5.6414e-09, 0.0),
    7: (-42.939, -6.6066e-04, -7.6087e-05, -3.4667e-06, 7.0934e-07, 9.1344e-08, -8.1587e-09, 0.0),
    8: (-56.495, -1.8226e-03, -6.8019e-05, 8.1983e-06, 4.6506e-07, 4.8088e-08, 1.3293e-09, 0.0),
    9: (-64.497, -2.263e-03, -5.5902e-05, -1.081e-05, -7.0146e-07, 6.455e-08, 7.5435e-09, 0.0),
    10: (-50.869, -1.5113e-03, -1.6101e-04, 3.9992e-06, 6.5367e-07, 3.6644e-08, -2.6946e-09, 0.0),
    11: (-89.985, -4.7009e-03, -1.6929e-04, 2.1437e-06, -1.4489e-06, -2.7199e-08, 3.1593e-09, 0.0),
    12: (-83.497, -3.088e-03, -1.327e-04, -3.832e-05, 1.3828e-06, 6.0302e-08, -1.259e-08, 0.0),
    13: (-89.967, -7.2957e-03, 7.8228e-04, -9.8981e-05, -1.5937e-05, 5.5263e-06, -5.0672e-07, 1.5687e-08),
    14: (0.8378, -1.2254e-03, 1.5399e-03, -4.1103e-04, 5.3841e-05, -3.0543e-06, 5.437e-08, 0.0),
    15: (-2.5057, -8.0991e-03, 1.9228e-03, -2.9157e-04, 2.8308e-05, -1.4498e-06, 2.9668e-08, -2.3696e-11),
    16: (-14.162, 2.5762e-03, -2.3817e-03, 3.2434e-04, -2.3044e-05, 5.1837e-07, 1.1681e-08, -3.8233e-10),
    17: (-2.2352, 1.0366e-02, -4.1042e-03, 5.7904e-04, -4.809e-05, 2.3051e-06, -5.8105e-08, 5.9311e-10),
    19: (-0.25353, -1.7592e-02, 5.369e-04, 3.5213e-05, -2.9847e-06, 8.8918e-08, -1.2167e-09, 6.2482e-12),
    20: (-1.2546, -2.0139e-02, 1.7821e-03, -1.1752e-04, 5.3096e-06, -1.4827e-07, 2.245e-09, -1.3897e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 19}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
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
