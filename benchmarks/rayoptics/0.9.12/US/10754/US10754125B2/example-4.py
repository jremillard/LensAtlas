"""US10754125B2/example-4: wide-angle lens, 5 elements, 2.47 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 2.47 / 1.8
HALF_FIELD = 52.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.03, None),  # 1: stop
    (2.6539, 0.4608, (1.544, 55.86)),
    (-500.3507, 0.1044, None),
    (100.0701, 0.4194, (1.535, 55.66)),
    (-2.4843, 0.3152, None),  # 5
    (-0.7912, 0.2001, (1.661, 20.37)),
    (-1.6698, 0.02, None),
    (8.3903, 0.5924, (1.544, 55.86)),
    (-1.4881, 0.02, None),
    (0.0, 0.3013, (1.614, 25.58)),  # 10
    (0.0, 0.1237, None),
    (0.9144, 0.4126, (1.535, 55.66)),
    (0.629, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.3059, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-2.63258, -7.511897e-02, 2.31129e-02, -2.749116e-01, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (0.0, -2.216251e-01, -8.69854e-02, -6.125782e-01, 7.026358e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (0.0, -1.509188e-01, -2.807985e-01, -1.86028e-01, -8.819706e-02, 4.382463e-01, 0.0, 0.0, 0.0, 0.0),
    5: (-7.917237, -1.500892e-01, 1.134042e-02, -3.609841e-01, -4.003738e-01, 2.116837e+00, -2.613524e+00, 1.066649e+00, 0.0, 0.0),
    6: (-1.045405, 7.15328e-02, -7.604364e-01, 3.227366e+00, -6.782123e+00, 7.672297e+00, -4.623159e+00, 1.315324e+00, 0.0, 0.0),
    7: (0.0, -8.012757e-02, -3.783734e-01, 2.37455e+00, -4.806053e+00, 5.003336e+00, -2.710484e+00, 6.119193e-01, 0.0, 0.0),
    8: (40.42719, -4.933426e-01, 1.439113e+00, -2.452508e+00, 2.779103e+00, -2.202493e+00, 1.141336e+00, -3.38297e-01, 4.202373e-02, 0.0),
    9: (-3.636609, -1.337301e-01, 7.387064e-01, -1.708771e+00, 2.303112e+00, -1.886041e+00, 9.077591e-01, -2.354152e-01, 2.562746e-02, 0.0),
    10: (0.0, 9.546355e-01, -1.772673e+00, 1.904511e+00, -1.48884e+00, 9.071041e-01, -4.49501e-01, 1.624357e-01, -3.582932e-02, 3.57861e-03),
    11: (0.0, 1.293156e+00, -2.747973e+00, 3.308634e+00, -2.632469e+00, 1.385081e+00, -4.722948e-01, 9.964229e-02, -1.174936e-02, 5.893388e-04),
    12: (-1.929494, -2.437873e-01, 3.950192e-03, -1.1202e-01, 2.153171e-01, -1.39615e-01, 4.556846e-02, -8.13994e-03, 7.625235e-04, -2.941679e-05),
    13: (-3.388291, -9.762711e-02, -6.599258e-02, 9.399156e-02, -4.434269e-02, 1.109211e-02, -1.582081e-03, 1.226534e-04, -4.218023e-06, 2.268033e-08),
}  # fmt: skip

opm = OpticalModel()
opm.radius_mode = True
sm, osp = opm["seq_model"], opm["optical_spec"]
osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=HALF_FIELD, flds=[0.0, HALF_FIELD])
osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
sm.do_apertures = False
sm.gaps[0].thi = 1e10
for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
out["ih"] = chief_ray_height(lens)
print(json.dumps(out))
