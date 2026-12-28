"""US9348114B2/table-18: miniature camera lens, 6 elements, 5.449 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 5.449 / 2
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.92125, 0.594779, (1.62, 23.4)),  # 1
    (3.14139, 0.264793, None),
    (3.12069, 1.292847, (1.65, 21.4)),
    (2.32332, 0.05, None),
    (2.06015, 1.143668, (1.565, 58)),  # 5
    (8.47702, 0.232515, None),
    (0.0, 0.75983, None),  # 7: stop
    (-2.50421, 1.249002, (1.565, 58)),
    (-2.30677, 0.052221, None),
    (8.7492, 3.168022, (1.565, 58)),  # 10
    (-2.69049, 0.796837, None),
    (-2.4952, 0.623473, (1.598, 24.2)),
    (8.13021, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.216837, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (1.229912, 9.47584e-04, 1.32606e-04, -1.17385e-05, 1.4929e-06, 0.0, 0.0),
    2: (-0.935603, -4.74843e-03, 3.1298e-04, 6.33686e-06, -3.96797e-07, 0.0, 0.0),
    3: (-0.281174, -9.28351e-03, -4.03349e-04, 9.9905e-05, -5.81518e-06, 0.0, 0.0),
    4: (0.748358, -1.01795e-02, 6.12311e-03, -1.36814e-03, 4.75179e-04, 0.0, 0.0),
    5: (0.38721, -9.08098e-03, 8.34784e-03, -1.61918e-03, 5.30822e-04, 0.0, 0.0),
    6: (9.096448, -8.08641e-04, -3.60987e-03, 1.88208e-03, -3.89135e-04, 0.0, 0.0),
    8: (2.891954, -5.42238e-03, -2.46295e-03, 1.55039e-03, -1.10744e-03, 0.0, 0.0),
    9: (0.478021, 2.27062e-03, -1.19506e-03, 5.57724e-04, -7.90749e-05, 0.0, 0.0),
    10: (-14.966262, 3.10177e-03, -7.7816e-05, 8.12453e-06, 3.16165e-07, -5.20137e-08, 4.70848e-10),
    11: (-1.659539, 2.60101e-03, -5.44835e-04, 6.06587e-05, 2.16201e-06, -6.43083e-08, -1.55462e-08),
    12: (-0.545137, 8.02598e-04, 1.02317e-03, 6.377e-06, -2.22939e-06, -1.16622e-07, 1.13321e-08),
    13: (-3.078285, -8.44328e-03, 3.13125e-04, -1.05629e-05, -2.28519e-07, 7.86726e-09, 3.82266e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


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
