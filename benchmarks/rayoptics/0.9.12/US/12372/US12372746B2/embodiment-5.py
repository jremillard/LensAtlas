"""US12372746B2/embodiment-5: wide-angle lens, 5 elements, 2.18 mm, f/2.39. RayOptics 0.9.12.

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
EPD = 2.18 / 2.39
HALF_FIELD = 53.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.5279, 0.238, (1.545, 56.1)),  # 1
    (2.9982, 0.05, None),
    (0.0, 0.165, None),  # 3: stop
    (21.3651, 0.35, (1.544, 56)),
    (-2.0662, 0.284, None),  # 5
    (-0.8458, 0.16, (1.669, 19.5)),
    (-1.1864, -0.156, None),
    (0.0, 0.196, None),
    (83.3333, 0.269, (1.562, 44.6)),
    (16.7023, 0.222, None),  # 10
    (0.6214, 0.437, (1.566, 37.4)),
    (0.6036, 0.466, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.273, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A28
    1: (2.84489, -2.61902683e-01, 4.40215305e-01, -5.88041205e+00, 2.08183168e+01, -4.43437956e+01, 3.63170399e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (15.5533, -2.42244025e-01, -5.67079746e-01, -1.90102514e+00, 1.69662455e+01, -8.36286098e+01, 1.47176873e+02, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-82.8988, -3.06425334e-01, -4.6744088e-01, -4.49181279e+00, 2.01808951e+01, -8.03089772e+01, 9.44324706e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (6.22154, -3.38221644e-01, -6.58873402e-01, 1.14240923e+00, -1.07052633e+01, 3.07025977e+01, -3.0989274e+01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-0.599068, -7.47623256e-01, -2.27370816e+00, 1.87548262e+01, -1.07847838e+02, 5.08814576e+02, -1.27995997e+03, 1.55721653e+03, -7.35391592e+02, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-1.03861, 1.41466246e+00, -1.86849562e+01, 9.18152839e+01, -3.03275555e+02, 7.38416893e+02, -1.22903418e+03, 1.27656999e+03, -7.38761031e+02, 1.82237077e+02, 0.0, 0.0, 0.0, 0.0),
    9: (90.0, 2.59078851e+00, -1.41929242e+01, 5.37293072e+01, -1.51498439e+02, 3.1118388e+02, -4.55296796e+02, 4.64611062e+02, -3.21217737e+02, 1.42811281e+02, -3.67086102e+01, 4.13389591e+00, 0.0, 0.0),
    10: (42.896, -1.45754637e+00, 1.73090876e+01, -8.12513833e+01, 2.32666019e+02, -4.5984475e+02, 6.59243469e+02, -6.98933906e+02, 5.48568113e+02, -3.14385057e+02, 1.2762649e+02, -3.46904957e+01, 5.6511967e+00, -4.16377164e-01),
    11: (-4.11639, -6.38484973e-01, 1.55631075e+00, -3.16939716e+00, 4.56987636e+00, -4.72989152e+00, 3.21022229e+00, -1.00386581e+00, -3.19883521e-01, 4.63907088e-01, -1.988155e-01, 4.04341286e-02, -3.29002129e-03, 0.0),
    12: (-2.38021, -7.54578198e-01, 1.69215767e+00, -2.84218774e+00, 3.41407896e+00, -2.95714226e+00, 1.85405801e+00, -8.39686728e-01, 2.72320346e-01, -6.21082005e-02, 9.63399069e-03, -9.55814924e-04, 5.36703069e-05, -1.25308743e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 9, 5: 11}  # number: front surface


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
