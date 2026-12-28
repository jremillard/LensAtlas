"""US11467380B2/embodiment-2: wide-angle lens, 5 elements, 1.429 mm, f/2.22. RayOptics 0.9.12.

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
EPD = 1.429 / 2.22
HALF_FIELD = 59.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.809, None),  # 1: stop
    (-2.901, 0.272, (1.545, 55.81)),
    (2.991, 0.533, None),
    (2.489, 0.651, (1.545, 55.81)),
    (-0.844, 0.054, None),  # 5
    (2.46, 0.224, (1.661, 20.53)),
    (1.309, 0.232, None),
    (-1.901, 0.623, (1.545, 55.81)),
    (-0.7, 0.045, None),
    (1.679, 0.354, (1.661, 20.53)),  # 10
    (0.706, 0.407, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.3, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-1.231, 1.1193e+00, -2.9069e+00, 7.5084e+00, -1.6023e+01, 2.5326e+01, -2.8007e+01, 2.0141e+01, -8.3622e+00, 1.5056e+00),
    3: (8.7896, 1.4187e+00, 2.8361e+00, -8.915e+01, 9.0374e+02, -5.1961e+03, 1.8327e+04, -3.9241e+04, 4.6893e+04, -2.4133e+04),
    4: (-4.5133, 8.1791e-01, -4.7101e+01, 1.3425e+03, -2.3296e+04, 2.4929e+05, -1.654e+06, 6.5813e+06, -1.428e+07, 1.2835e+07),
    5: (-2.8166, 5.7189e-01, -4.22e+01, 7.1514e+02, -7.5049e+03, 5.1328e+04, -2.293e+05, 6.4337e+05, -1.0269e+06, 7.0951e+05),
    6: (8.9118, 5.8506e-01, -4.032e+01, 5.8454e+02, -5.3049e+03, 3.153e+04, -1.2262e+05, 2.9956e+05, -4.1596e+05, 2.495e+05),
    7: (-2.1103, 6.328e-01, -2.0264e+01, 1.9759e+02, -1.1749e+03, 4.4604e+03, -1.0805e+04, 1.6123e+04, -1.3501e+04, 4.8576e+03),
    8: (1.7179, 8.6657e-01, -3.0781e+00, -2.4065e+00, 6.9553e+01, -2.9464e+02, 6.502e+02, -8.3362e+02, 5.9652e+02, -1.8554e+02),
    9: (-1.7946, 6.6549e-01, -5.438e+00, 2.2209e+01, -7.7056e+01, 2.1033e+02, -3.8187e+02, 4.1629e+02, -2.448e+02, 6.0327e+01),
    10: (-6.5149, -3.9922e-02, -5.4219e+00, 2.2314e+01, -6.2283e+01, 1.2817e+02, -1.78e+02, 1.5035e+02, -6.8528e+01, 1.2892e+01),
    11: (-2.3445, -1.0223e+00, 1.4532e+00, -1.5162e+00, 1.1125e+00, -4.2989e-01, -9.8172e-02, 1.9361e-01, -8.0542e-02, 1.1647e-02),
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
