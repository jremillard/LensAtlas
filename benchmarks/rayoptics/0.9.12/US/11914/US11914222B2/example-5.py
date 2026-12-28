"""US11914222B2/example-5: miniature camera lens, 5 elements, 3.82 mm, f/2.48. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
OBJECT_DISTANCE = 391.5783
STOP = 1
EPD = 3.82 / 2.48
HALF_FIELD = 39.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.2393, None),  # 1: stop
    (1.4002, 0.4447, (1.55, 56.1)),
    (6.3729, 0.1571, None),
    (7.8623, 0.2, (1.68, 19.2)),
    (3.0259, 0.4822, None),  # 5
    (-65.5335, 0.2029, (1.67, 20.4)),
    (17.003, 0.262, None),
    (98.2409, 0.9422, (1.55, 56.1)),
    (-1.9027, 0.5975, None),
    (3.9463, 0.4335, (1.54, 55.9)),  # 10
    (1.0684, 0.4031, None),
    (0.0, 0.2164, (1.52, 64.2)),
    (0.0, 0.3084, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.2422, 2.4144e-02, 1.037e-01, -7.4757e-01, 4.4791e+00, -1.6492e+01, 3.8411e+01, -5.4139e+01, 4.2123e+01, -1.3753e+01),
    3: (56.299, -4.5268e-02, 7.4807e-02, -7.1602e-01, 5.6451e+00, -2.6045e+01, 7.1538e+01, -1.1529e+02, 1.0087e+02, -3.7033e+01),
    4: (-90.0, -6.6831e-02, 1.6263e-01, -6.5451e-01, 5.3163e+00, -2.5338e+01, 6.9999e+01, -1.1207e+02, 9.6485e+01, -3.4528e+01),
    5: (3.8759, -7.1419e-02, 3.2049e-01, -1.6251e+00, 9.3303e+00, -3.3697e+01, 7.5523e+01, -1.0154e+02, 7.4932e+01, -2.3205e+01),
    6: (1.7444, -3.1093e-01, 1.3082e-01, -5.92e-01, 2.8795e+00, -8.7865e+00, 1.5777e+01, -1.5848e+01, 8.4207e+00, -1.893e+00),
    7: (-45.5633, -3.0494e-01, 1.3556e-01, -2.3552e-01, 7.8402e-01, -1.7256e+00, 2.288e+00, -1.6278e+00, 5.7234e-01, -7.8544e-02),
    8: (90.0, -5.3419e-02, -8.9458e-03, 3.7463e-02, 2.0358e-02, -5.1279e-02, 3.2599e-02, -1.0232e-02, 1.6414e-03, -1.079e-04),
    9: (-6.5354, -1.2659e-01, 1.3569e-01, -1.316e-01, 1.1483e-01, -6.1779e-02, 1.9614e-02, -3.648e-03, 3.7002e-04, -1.5867e-05),
    10: (-90.0, -3.4653e-01, 2.3347e-01, -9.4258e-02, 2.6598e-02, -5.2527e-03, 7.0416e-04, -6.0749e-05, 3.0365e-06, -6.6798e-08),
    11: (-6.0818, -1.4129e-01, 8.6601e-02, -3.6876e-02, 1.0905e-02, -2.2454e-03, 3.1344e-04, -2.8183e-05, 1.4699e-06, -3.3661e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
