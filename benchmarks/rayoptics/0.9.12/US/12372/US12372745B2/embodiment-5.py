"""US12372745B2/embodiment-5: wide-angle lens, 5 elements, 2.981 mm, f/2.6. RayOptics 0.9.12.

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
EPD = 2.981 / 2.6
HALF_FIELD = 45.45

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.673, 0.31, (1.705, 28.21)),  # 1
    (2.549, 0.286, None),
    (0.0, 0.01, None),  # 3: stop
    (23.562, 0.757, (1.56, 51.83)),
    (-1.362, 0.224, None),  # 5
    (8.39, 0.316, (1.671, 19.243)),
    (2.575, 0.624, None),
    (-6.367, 0.917, (1.627, 39.35)),
    (-1.271, 0.341, None),
    (2.879, 0.45, (1.636, 23.785)),  # 10
    (0.888, 0.35, None),
    (0.0, 0.21, (1.517, 64.167)),
    (0.0, 0.455, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-56.249, 2.7568e-01, -3.0155e-01, 5.7623e-01, -9.6861e-01, 1.1415e+00, -1.1506e+00, 1.2709e+00, -1.2146e+00, 5.1066e-01),
    2: (-2.2838, 3.2524e-01, -1.8389e-01, 3.5435e+00, -3.1468e+01, 1.8743e+02, -6.9806e+02, 1.5872e+03, -2.0103e+03, 1.0888e+03),
    4: (39.349, 4.5881e-02, -5.5597e-01, 8.0154e+00, -7.236e+01, 3.9411e+02, -1.3102e+03, 2.5884e+03, -2.7695e+03, 1.2273e+03),
    5: (-3.3133, -2.244e-01, 9.5516e-02, 5.0787e-01, -5.6675e+00, 2.4347e+01, -6.2972e+01, 9.8115e+01, -8.3281e+01, 2.9181e+01),
    6: (67.806, -2.2923e-01, 4.0762e-01, -8.0319e-01, 1.3852e+00, -2.4544e+00, 3.9133e+00, -4.4136e+00, 2.9561e+00, -8.6659e-01),
    7: (-5.8701, -1.6631e-01, 2.7771e-01, -3.5069e-01, 4.7079e-01, -1.0176e+00, 1.9192e+00, -2.1855e+00, 1.3256e+00, -3.2793e-01),
    8: (1.1673, 1.9008e-02, -9.4028e-02, 2.2172e-01, -3.083e-01, 3.1585e-01, -2.1394e-01, 8.4251e-02, -1.6909e-02, 1.1427e-03),
    9: (-1.0688, 3.6484e-02, -5.7797e-03, -1.93e-01, 5.4173e-01, -7.0599e-01, 5.2255e-01, -2.2027e-01, 4.8798e-02, -4.3959e-03),
    10: (-2.9028, -3.5681e-01, -1.1742e-02, 3.6562e-01, -4.2807e-01, 2.5842e-01, -9.1438e-02, 1.8974e-02, -2.1322e-03, 1.0002e-04),
    11: (-1.2523, -5.8004e-01, 5.2491e-01, -3.3847e-01, 1.5346e-01, -4.8071e-02, 1.0114e-02, -1.358e-03, 1.0478e-04, -3.5264e-06),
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
