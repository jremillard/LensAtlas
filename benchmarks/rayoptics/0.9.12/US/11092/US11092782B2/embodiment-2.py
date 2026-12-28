"""US11092782B2/embodiment-2: wide-angle lens, 7 elements, 3.01 mm. RayOptics 0.9.12.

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
EPD = 3.01 / 4  # the F-number is not given, and no result depends on it
HALF_FIELD = 46.28

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1017, None),  # 1: stop
    (1.9248, 0.5483, (1.546, 56.11)),
    (7.4139, 0.1, None),
    (7.1478, 0.24, (1.656, 21.52)),
    (4.1912, 0.1, None),  # 5
    (2.7605, 0.2186, (1.656, 21.52)),
    (3.2219, 0.1, None),
    (2.8996, 0.2196, (1.656, 21.52)),
    (2.9822, 0.1036, None),
    (-4.1673, 0.8492, (1.546, 56.11)),  # 10
    (-0.9723, 0.1, None),
    (4.6386, 0.28, (1.656, 21.52)),
    (2.7593, 0.1384, None),
    (2.9386, 0.3026, (1.546, 56.11)),
    (0.9066, 0.589, None),  # 15
    (0.0, 0.21, (1.517, 64.17)),
    (0.0, 0.1859, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.1011, -3.7326e-02, 2.154e-01, -1.8775e+00, 7.9968e+00, -1.9318e+01, 2.4208e+01, -1.235e+01, 0.0, 0.0),
    3: (-21.4112, -9.9108e-02, -1.4281e-01, 1.8532e-01, -1.0134e+00, 2.1713e+00, -2.412e+00, 1.1649e+00, 0.0, 0.0),
    4: (17.4263, -9.2718e-02, -2.8319e-02, -1.371e-01, -3.7457e-02, -1.4515e-01, 3.2261e-01, -7.3662e-02, 0.0, 0.0),
    5: (-58.8254, -5.8507e-03, -5.7444e-02, -4.2168e-02, 2.1844e-01, -1.0453e+00, 1.2746e+00, -4.6402e-01, 0.0, 0.0),
    6: (-8.5667, -1.0157e-01, 4.762e-01, -3.2138e+00, 9.2605e+00, -1.5249e+01, 1.2958e+01, -4.2871e+00, 0.0, 0.0),
    7: (-15.4378, -5.5654e-02, 3.414e-01, -1.4706e+00, 2.7654e+00, -3.0623e+00, 1.9044e+00, -4.8259e-01, 0.0, 0.0),
    8: (-90.6424, 1.4569e-01, -1.6041e+00, 4.9344e+00, -9.2877e+00, 1.064e+01, -6.6443e+00, 1.709e+00, 0.0, 0.0),
    9: (-26.2875, 9.1686e-02, -7.8911e-01, 1.8517e+00, -2.6904e+00, 2.432e+00, -1.2178e+00, 2.5375e-01, 0.0, 0.0),
    10: (-99.0, 5.5382e-02, 8.3493e-02, -4.2422e-01, 7.2717e-01, -6.0371e-01, 2.4857e-01, -4.1924e-02, 0.0, 0.0),
    11: (-2.824, -2.2446e-02, -2.7559e-01, 7.1916e-01, -9.7682e-01, 7.6854e-01, -3.0553e-01, 4.7168e-02, 0.0, 0.0),
    12: (-99.0, 2.4875e-01, -9.0372e-01, 1.1181e+00, -6.6717e-01, -5.2515e-02, 3.4829e-01, -2.2013e-01, 6.0151e-02, -6.2835e-03),
    13: (-38.9419, 4.9069e-01, -1.3698e+00, 1.8235e+00, -1.5751e+00, 8.9285e-01, -3.2409e-01, 7.1985e-02, -8.8715e-03, 4.6346e-04),
    14: (0.6012, -2.5885e-01, 1.3795e-01, -1.5528e-01, 1.548e-01, -8.595e-02, 2.7219e-02, -4.9685e-03, 4.8921e-04, -2.0205e-05),
    15: (-5.2557, -2.2137e-01, 1.9908e-01, -1.362e-01, 7.0771e-02, -2.5933e-02, 6.2114e-03, -9.1055e-04, 7.3662e-05, -2.5106e-06),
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
