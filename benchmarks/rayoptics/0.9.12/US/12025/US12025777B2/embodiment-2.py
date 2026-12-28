"""US12025777B2/embodiment-2: wide-angle lens, 8 elements, 3.99 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 3.99 / 1.85
HALF_FIELD = 47.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-12.105, 0.363, (1.566, 37.4)),  # 1
    (-12.973, 0.503, None),
    (0.0, -0.203, None),  # 3: stop
    (2.929, 0.497, (1.545, 56.1)),
    (104.089, 0.035, None),  # 5
    (3.915, 0.25, (1.65, 21.5)),
    (3.014, 0.392, None),
    (9.486, 0.325, (1.669, 19.5)),
    (4.392, 0.03, None),
    (5.94, 0.695, (1.544, 56)),  # 10
    (-9.926, 0.47, None),
    (487.057, 0.38, (1.566, 37.4)),
    (3.775, 0.03, None),
    (1.669, 0.6, (1.544, 56)),
    (6.858, 0.714, None),  # 15
    (1.703, 0.435, (1.566, 37.4)),
    (1.001, 0.478, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.174, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A18
    1: (13.139, -1.6403e-03, 2.9776e-03, 2.4022e-05, 2.1356e-05, 1.1824e-05, -5.2113e-06, 0.0, 0.0),
    2: (-80.0, 3.4196e-03, 2.0031e-03, 1.348e-03, 1.032e-04, -9.8802e-05, 5.5861e-05, 0.0, 0.0),
    4: (0.13664, 1.9848e-03, -4.0186e-03, -4.679e-03, 2.2304e-03, 8.3065e-04, -3.2332e-04, 0.0, 0.0),
    5: (-80.0, -1.7314e-02, -2.5107e-02, 2.3016e-02, -1.1856e-02, 4.3107e-03, -7.5383e-04, 1.2251e-04, 0.0),
    6: (-22.218, 3.6332e-02, -4.6814e-02, 3.9357e-02, -1.7799e-02, 3.681e-03, -3.4396e-04, 0.0, 0.0),
    7: (-4.0228, 9.3343e-03, -4.2128e-03, -1.0473e-03, 3.4205e-03, -3.9823e-03, 8.79e-04, -2.0171e-04, 0.0),
    8: (-80.0, -4.5582e-02, 2.1744e-02, -4.5635e-02, 3.7332e-02, -1.4735e-02, 1.9878e-03, 0.0, 0.0),
    9: (-2.2529, -7.4893e-02, 7.152e-02, -6.0955e-02, 2.4525e-02, -3.6442e-03, 1.4462e-04, 0.0, 0.0),
    10: (-31.783, -3.4711e-02, 6.4653e-02, -5.4604e-02, 2.1121e-02, -3.422e-03, 1.8691e-04, 0.0, 0.0),
    11: (-80.0, -1.4709e-02, -2.2664e-02, 2.6772e-02, -2.3461e-02, 1.3348e-02, -4.2188e-03, 5.5285e-04, 0.0),
    12: (50.0, 3.7538e-02, -1.9212e-02, 6.4956e-03, -3.825e-03, 1.221e-03, -1.7349e-04, 2.6243e-06, 0.0),
    13: (-1.0, -1.5503e-01, 1.215e-01, -6.2017e-02, 1.953e-02, -4.0118e-03, 5.3962e-04, -4.3316e-05, 1.5408e-06),
    14: (-5.7016, 7.3163e-04, 5.3721e-03, -1.0933e-02, 3.6448e-03, -6.1091e-04, 5.6399e-05, -2.1999e-06, 0.0),
    15: (-0.17558, 9.6457e-02, -6.118e-02, 1.6504e-02, -2.8256e-03, 3.0977e-04, -2.1101e-05, 7.1221e-07, 0.0),
    16: (-9.8536, -1.0003e-01, 1.1219e-02, 5.7029e-04, -2.7127e-04, 3.8792e-05, -2.9421e-06, 8.8644e-08, 0.0),
    17: (-4.0664, -6.408e-02, 1.85e-02, -3.269e-03, 2.0462e-04, 2.0585e-05, -4.1306e-06, 2.4358e-07, -5.0282e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
