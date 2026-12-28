"""US11592647B2/embodiment-6: miniature camera lens, 5 elements, 3.5 mm, f/1.41. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 450.0
STOP = 3
EPD = 3.5 / 1.41
HALF_FIELD = 40.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (2.5864, 0.445, (1.62, 23.5)),  # 1
    (3.734, 0.14, None),
    (0.0, 0.2806, None),  # 3: stop
    (-256.867, 0.5, (1.64, 20.4)),
    (17.3264, 0.1531, None),  # 5
    (1.5014, 0.4607, (1.62, 23.5)),
    (2.2654, 0.7552, None),
    (-2.5292, 0.88, (1.64, 20.4)),
    (-1.4381, 0.03, None),
    (1.6232, 0.5593, (1.62, 23.5)),  # 10
    (1.0225, 0.7814, None),
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.4602, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-8.5936, 4.6318e-02, -3.737e-02, 2.9842e-02, -2.747e-02, 1.0276e-02, 3.386e-03, -4.85e-03, 1.673e-03, -1.9e-04),
    2: (-12.3954, 8.391e-03, -5.667e-02, 1.7534e-01, -3.929e-01, 5.2027e-01, -4.2649e-01, 2.1243e-01, -5.893e-02, 7.008e-03),
    4: (99.0, -7.389e-02, 1.1298e-01, -3.2446e-01, 5.9592e-01, -7.3047e-01, 5.7593e-01, -2.8021e-01, 7.6584e-02, -9e-03),
    5: (-32.332, -2.8922e-01, 3.658e-01, -4.9986e-01, 5.6616e-01, -4.8321e-01, 2.867e-01, -1.0994e-01, 2.4338e-02, -2.36e-03),
    6: (-0.1869, -2.2754e-01, 1.8886e-01, -2.727e-01, 2.681e-01, -1.8056e-01, 7.9351e-02, -2.199e-02, 3.574e-03, -2.7e-04),
    7: (-2.0071, 7.4486e-02, -1.2554e-01, 8.2923e-02, -3.321e-02, 9.167e-03, -2.97e-03, 1.194e-03, -3e-04, 3.05e-05),
    8: (-1.78, 8.1003e-02, -1.0698e-01, 1.2479e-01, -1.0715e-01, 6.9128e-02, -2.889e-02, 7.015e-03, -8.7e-04, 3.98e-05),
    9: (-0.9694, 7.0821e-02, -6.942e-02, 6.764e-02, -5.589e-02, 3.5073e-02, -1.499e-02, 4.154e-03, -6.6e-04, 4.49e-05),
    10: (-2.1865, -1.0256e-01, 4.8829e-02, -2.374e-02, 1.0128e-02, -3.22e-03, 7e-04, -9.7e-05, 7.6e-06, -2.6e-07),
    11: (-3.2349, -5.484e-02, 2.9668e-02, -1.581e-02, 6.402e-03, -1.79e-03, 3.29e-04, -3.8e-05, 2.45e-06, -6.8e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


def build(table, epd, angle=0.0, distance=1e10, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=angle, flds=[0.0, angle])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = distance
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


lens = build(ROWS, EPD, HALF_FIELD, distance=OBJECT_DISTANCE)
out = {"f": first_order(lens).efl}
# The half field is the angle of the chief ray. The same ray is traced with the object at
# infinity. A close object point would be placed with the paraxial entrance pupil, and its
# chief ray has another angle.
out["ih"] = chief_ray_height(build(ROWS, EPD, HALF_FIELD))
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
