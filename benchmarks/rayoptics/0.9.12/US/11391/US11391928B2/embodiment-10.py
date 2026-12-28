"""US11391928B2/embodiment-10: telephoto lens, 6 elements, 25.8 mm, f/3.25. RayOptics 0.9.12.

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
EPD = 25.8 / 3.25
HALF_FIELD = 11.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.816, None),  # 1: stop
    (9.133, 2.77, (1.534, 56)),
    (183.818, 0.464, None),
    (10.102, 0.959, (1.679, 18.4)),
    (6.056, 0.402, None),  # 5
    (19.604, 0.55, (1.544, 56)),
    (5.638, 0.587, None),
    (20.765, 2.137, (1.544, 56)),
    (-6.309, 0.08, None),
    (-48.107, 0.666, (1.686, 18.4)),  # 10
    (-35.551, 0.08, None),
    (4.08, 0.6, (1.534, 56)),
    (2.967, 11.628, None),
    (0.0, 0.438, (1.517, 64.2)),
    (0.0, 6.374, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.063129, 7.9646e-05, -2.4825e-05, 1.7704e-06, -1.5886e-07, 3.5965e-09, -2.9201e-11, 0.0),
    3: (50.0, 1.5686e-03, 6.57e-05, -5.7525e-06, -4.8161e-07, 3.9205e-08, -8.231e-10, 0.0),
    4: (0.27507, -4.2762e-03, 8.0553e-04, -9.388e-05, 6.1259e-06, -1.9725e-07, 2.3257e-09, 0.0),
    5: (0.027952, -7.5218e-03, 1.7031e-03, -2.5341e-04, 2.0772e-05, -8.3956e-07, 1.2859e-08, 0.0),
    6: (12.46, 2.3303e-04, 8.1155e-04, -1.3368e-04, 1.0546e-05, -3.451e-07, -2.2535e-09, 2.4317e-10),
    7: (0.66885, -1.2274e-03, 5.3599e-05, 1.6548e-06, -1.8284e-07, -3.8026e-08, 5.8124e-10, 0.0),
    8: (15.002, 2.1618e-03, 6.6543e-06, -1.9768e-06, -1.3919e-07, 1.9514e-08, -6.3502e-10, 0.0),
    9: (-13.489, 2.0585e-03, 4.4262e-06, -2.5347e-05, 5.2769e-06, -5.4466e-07, 2.8757e-08, -5.8117e-10),
    10: (-90.0, 2.6174e-03, -5.9614e-04, 9.1659e-05, -9.713e-06, 6.5145e-07, -1.9039e-08, 6.537e-11),
    11: (-20.528, 2.0992e-03, -7.3804e-04, 1.4823e-04, -1.975e-05, 1.6092e-06, -6.6215e-08, 1.0047e-09),
    12: (-6.9645, -8.8972e-04, -7.0061e-04, 1.1407e-04, -1.5526e-05, 1.4214e-06, -7.094e-08, 1.4011e-09),
    13: (-4.8956, -3.515e-03, -2.6797e-05, -6.8389e-06, 1.6108e-06, -9.9928e-08, 1.3336e-09, 3.2541e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
