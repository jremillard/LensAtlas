"""US11092782B2/embodiment-4: wide-angle lens, 7 elements, 3.02 mm. RayOptics 0.9.12.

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
EPD = 3.02 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1397, None),  # 1: stop
    (1.8995, 0.5256, (1.546, 56.11)),
    (4.6065, 0.1, None),
    (4.7154, 0.2656, (1.656, 21.52)),
    (4.6314, 0.1002, None),  # 5
    (3.1919, 0.2046, (1.656, 21.52)),
    (3.541, 0.1187, None),
    (2.289, 0.1997, (1.656, 21.52)),
    (2.2101, 0.1096, None),
    (-5.4167, 0.8626, (1.546, 56.11)),  # 10
    (-1.0227, 0.1, None),
    (6.766, 0.28, (1.656, 21.52)),
    (3.6798, 0.1403, None),
    (2.9527, 0.3087, (1.546, 56.11)),
    (0.902, 0.5812, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1781, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.0757, -3.1951e-02, 7.036e-02, -6.1751e-01, 2.2761e+00, -4.8979e+00, 5.4278e+00, -2.4542e+00, 0.0, 0.0),
    3: (4.0349, -1.123e-01, -1.3511e-01, 3.4853e-01, -1.0567e+00, 1.4132e+00, -1.055e+00, 4.2782e-01, 0.0, 0.0),
    4: (20.2446, -9.6998e-02, -2.5587e-01, 1.2941e+00, -3.9711e+00, 6.217e+00, -5.3828e+00, 2.0231e+00, 0.0, 0.0),
    5: (-61.9603, 7.6922e-03, -2.4471e-01, 5.4563e-01, -5.4716e-01, -5.1302e-01, 1.0349e+00, -4.027e-01, 0.0, 0.0),
    6: (-6.2664, -3.8167e-02, 3.0581e-01, -3.1143e+00, 9.5045e+00, -1.561e+01, 1.303e+01, -4.2274e+00, 0.0, 0.0),
    7: (-10.2326, -5.7645e-02, 5.1123e-01, -2.2613e+00, 4.5236e+00, -5.21e+00, 3.2869e+00, -8.4741e-01, 0.0, 0.0),
    8: (-61.7955, 9.7132e-02, -1.3635e+00, 4.1e+00, -7.4524e+00, 8.1703e+00, -4.8503e+00, 1.1754e+00, 0.0, 0.0),
    9: (-29.0475, 8.6566e-02, -7.6419e-01, 1.8195e+00, -2.6563e+00, 2.3942e+00, -1.1902e+00, 2.4487e-01, 0.0, 0.0),
    10: (-96.1028, 5.6548e-02, 7.3963e-02, -3.9486e-01, 7.0512e-01, -6.0502e-01, 2.548e-01, -4.3376e-02, 0.0, 0.0),
    11: (-2.7733, -1.1315e-02, -2.9017e-01, 7.1098e-01, -9.3801e-01, 7.1649e-01, -2.7603e-01, 4.1303e-02, 0.0, 0.0),
    12: (-98.8718, 2.5869e-01, -9.4933e-01, 1.1374e+00, -5.5769e-01, -2.7174e-01, 5.4097e-01, -3.1093e-01, 8.241e-02, -8.5105e-03),
    13: (-35.209, 5.1061e-01, -1.455e+00, 1.968e+00, -1.7031e+00, 9.5936e-01, -3.4509e-01, 7.5924e-02, -9.2725e-03, 4.804e-04),
    14: (0.6136, -2.6736e-01, 1.3949e-01, -1.5414e-01, 1.5576e-01, -8.7487e-02, 2.793e-02, -5.1273e-03, 5.069e-04, -2.0997e-05),
    15: (-5.4347, -2.3379e-01, 2.3266e-01, -1.8215e-01, 1.0341e-01, -3.9337e-02, 9.5405e-03, -1.4053e-03, 1.1421e-04, -3.92e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
