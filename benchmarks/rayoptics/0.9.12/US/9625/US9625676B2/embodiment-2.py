"""US9625676B2/embodiment-2: wide-angle lens, 5 elements, 3.034 mm, f/1.4. RayOptics 0.9.12.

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
EPD = 3.034 / 1.4
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.25671, 0.618596, (1.514, 56.8)),  # 1
    (2.17695, 3.59367, None),
    (0.0, -0.45087, None),  # 3: stop
    (3.19998, 0.991506, (1.565, 58)),
    (-12.1921, 0.861099, None),  # 5
    (-9.57302, 1.688494, (1.565, 58)),
    (-2.0807, 0.05, None),
    (-13.9663, 1.241209, (1.565, 58)),
    (-3.8856, 0.752472, None),
    (-2.31282, 0.65747, (1.65, 21.4)),  # 10
    (40.0241, 0.1, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.345892, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-0.063097, 4.12857e-03, 5.33e-04, 2.08672e-05, -1.77706e-05, 1.65599e-06, -6.41659e-08),
    2: (-0.636011, 1.6609e-02, 2.43633e-04, 1.70214e-03, -2.0968e-04, -2.31553e-05, 1.01291e-05),
    4: (-7.332739, 3.00766e-02, -2.13e-03, -4.10871e-04, 1.91916e-03, -9.57323e-04, 1.97822e-04),
    5: (45.57282, 1.27111e-02, -1.58547e-02, 2.10022e-02, -9.79115e-03, 1.45551e-03, 1.89281e-04),
    6: (34.992378, -3.29444e-02, 3.31871e-03, -2.37243e-03, -2.06193e-03, 1.32959e-03, -3.78323e-04),
    7: (-2.916895, -1.62332e-02, -1.77972e-03, -3.01884e-04, -4.77616e-06, 1.31363e-05, -5.31158e-06),
    8: (-2.334474, 8.85524e-03, -8.44266e-04, -3.31823e-05, -1.87263e-05, -1.96543e-06, -2.41878e-07),
    9: (0.825039, -2.94779e-03, 3.34787e-03, -6.01739e-05, -5.79147e-05, -6.75657e-06, 1.13576e-06),
    10: (-0.308735, 1.19059e-03, 8.34248e-04, 1.02036e-04, -1.5549e-05, -1.52727e-06, 2.97845e-07),
    11: (-50.0, -4.42662e-06, -8.12234e-04, 3.48047e-05, 3.45577e-06, 1.49766e-07, -2.61195e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
