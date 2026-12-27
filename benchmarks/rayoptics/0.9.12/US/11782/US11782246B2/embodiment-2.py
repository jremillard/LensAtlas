"""US11782246B2/embodiment-2: wide-angle lens, 5 elements, 1.461 mm, f/2.31. RayOptics 0.9.12.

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
EPD = 1.461 / 2.31
HALF_FIELD = 51.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.781, None),  # 1: stop
    (8.534, 0.227, (1.5444, 55.82)),
    (2.158, 0.57, None),
    (2.291, 0.612, (1.5444, 55.82)),
    (-1.569, 0.338, None),  # 5
    (-8.082, 0.347, (1.67, 19.39)),
    (13.256, 0.095, None),
    (-1.593, 0.558, (1.5444, 55.82)),
    (-0.623, 0.02, None),
    (0.726, 0.319, (1.67, 19.39)),  # 10
    (0.43, 0.499, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.088, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (85.52, 7.184e-01, -1.145e+00, 2.0132e+00, 2.9183e-01, -1.4284e+01, 4.5347e+01, -7.1633e+01, 5.9088e+01, -2.0394e+01),
    3: (8.981, 8.9148e-01, 5.5904e-02, -1.7858e+01, 1.9586e+02, -1.2067e+03, 4.7476e+03, -1.157e+04, 1.5933e+04, -9.5332e+03),
    4: (-15.887, 6.5739e-02, -4.6859e+00, 1.5212e+02, -3.342e+03, 4.3932e+04, -3.549e+05, 1.7162e+06, -4.5554e+06, 5.087e+06),
    5: (0.042281, -5.6635e-01, 8.807e-01, -1.3329e+01, 1.0628e+02, -6.3777e+02, 2.5223e+03, -6.3045e+03, 8.9549e+03, -5.597e+03),
    6: (99.0, -8.3497e-01, 4.1365e-01, -1.0134e+01, 7.0608e+01, -2.5793e+02, 4.5638e+02, -1.1297e+02, -8.0708e+02, 8.5241e+02),
    7: (-99.0, 2.1849e-01, -2.4456e+00, 8.1502e+00, -2.0964e+01, 4.2915e+01, -6.1133e+01, 5.4917e+01, -2.7846e+01, 6.0744e+00),
    8: (-54.048, 1.8823e-01, 5.2874e-01, -6.2655e+00, 1.9803e+01, -3.295e+01, 3.2798e+01, -1.99e+01, 6.8979e+00, -1.0668e+00),
    9: (-0.92963, 4.0644e-01, 2.2184e-01, -3.8301e+00, 1.312e+01, -2.5514e+01, 3.2071e+01, -2.5324e+01, 1.125e+01, -2.1254e+00),
    10: (-5.4234, -6.9927e-02, -2.7108e-01, 2.4143e-01, 1.2793e-01, -3.9487e-01, 3.3483e-01, -1.4823e-01, 3.4898e-02, -3.447e-03),
    11: (-3.2102, -1.6032e-01, 4.6005e-02, 1.465e-02, -7.005e-03, -7.7099e-03, 6.8079e-03, -2.2184e-03, 3.39e-04, -2.0218e-05),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
