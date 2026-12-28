"""US9482847B1/embodiment-6: wide-angle lens, 6 elements, 3.202 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.202 / 2.4
HALF_FIELD = 50.001

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.019, None),  # 1: stop
    (2.718797781, 0.468, (1.565, 58)),
    (28.45024666, 0.271, None),
    (-9.911435762, 0.619, (1.565, 58)),
    (-2.711744868, 0.42, None),  # 5
    (-0.8375783, 0.359, (1.65, 21.4)),
    (-1.016932481, 0.05, None),
    (109.3059869, 0.8, (1.565, 58)),
    (-1.32093355, 0.05, None),
    (-1.63984928, 0.237, (1.65, 21.4)),  # 10
    (-1.398026532, 0.05, None),
    (16.18641495, 0.411, (1.607, 26.6)),
    (0.942617937, 0.6, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 0.496, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.533574, -4.148899e-02, -4.33596e-02, 1.531088e-02, -7.330333e-02, 0.0, 0.0),
    3: (13.59259, -8.560123e-02, -6.855367e-02, -3.59797e-02, -3.171853e-02, 0.0, 0.0),
    4: (42.91813, -1.110779e-01, -5.900091e-02, -3.38985e-02, -9.64098e-02, 0.0, 0.0),
    5: (-7.260579, -1.350026e-01, -1.188942e-02, -5.207262e-03, -1.6407e-02, 0.0, 0.0),
    6: (-0.8684821, 1.242346e-02, 4.356517e-02, 2.384762e-02, -3.886855e-03, 0.0, 0.0),
    7: (-0.9755421, 3.056477e-02, -3.580102e-03, 2.03429e-02, 1.267833e-04, 0.0, 0.0),
    8: (50.0, -1.566155e-02, -2.777111e-03, -5.211884e-04, 2.82789e-04, 0.0, 0.0),
    9: (-7.362394, -1.424094e-02, 5.121533e-03, 1.426417e-03, -6.988744e-04, 0.0, 0.0),
    10: (-30.44498, -8.378713e-03, -1.180107e-03, -9.27806e-04, 1.847226e-04, 4.432661e-05, -3.177369e-05),
    11: (-29.8475, -4.374818e-03, -1.375009e-03, 1.237652e-04, -3.498573e-05, -1.56286e-05, 2.048379e-06),
    12: (17.07193, -4.699986e-02, 7.6655e-03, -5.550166e-04, 2.669812e-05, 4.009994e-06, -2.554922e-06),
    13: (-6.884544, -2.020136e-02, 1.746632e-03, -4.435729e-05, -4.755952e-06, -1.840945e-07, 5.89374e-09),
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
