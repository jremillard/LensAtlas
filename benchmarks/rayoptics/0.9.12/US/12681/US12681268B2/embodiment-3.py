"""US12681268B2/embodiment-3: wide-angle lens, 6 elements, 1.954 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.954 / 2.2
HALF_FIELD = 54.73

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.165, 0.255, (1.5444, 56)),  # 1
    (-13.257, 0.148, None),
    (1.248, 0.27, (1.5876, 29)),
    (1.4, 0.283, None),
    (0.0, -0.024, None),  # 5: stop
    (3.116, 0.471, (1.5444, 56)),
    (-1.959, 0.144, None),
    (6.254, 0.233, (1.661, 20.53)),
    (2.992, 0.262, None),
    (-2.156, 0.688, (1.5444, 56)),  # 10
    (-0.545, 0.04, None),
    (1.891, 0.354, (1.6153, 26)),
    (0.554, 0.596, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.448, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-40.239, 5.6439e-01, -9.3316e-01, 1.2703e+00, -1.0184e+00, 1.1708e-01, 6.8322e-01, -7.22e-01, 3.1541e-01, -5.2028e-02),
    2: (99.0, 1.455e+00, -4.773e+00, 1.7688e+01, -5.7108e+01, 1.3824e+02, -2.3029e+02, 2.4641e+02, -1.535e+02, 4.3061e+01),
    3: (-3.6099, 4.1849e-01, -2.7291e+00, 1.1527e+01, -4.7927e+01, 1.5281e+02, -3.3719e+02, 4.7185e+02, -3.6306e+02, 1.1348e+02),
    4: (3.5925, -2.5157e-01, -2.045e-01, -9.6116e+00, 1.5884e+02, -1.4281e+03, 7.4919e+03, -2.2999e+04, 3.8336e+04, -2.6838e+04),
    6: (0.95113, -7.1742e-03, -4.0194e-02, 7.2471e-01, -2.3483e+01, 2.4855e+02, -1.3817e+03, 4.2318e+03, -6.7425e+03, 4.3051e+03),
    7: (1.2115, -4.4675e-01, 1.0957e+00, -7.0937e+00, 3.4398e+01, -8.4494e+01, -5.2004e+01, 8.2804e+02, -1.821e+03, 1.3348e+03),
    8: (41.136, -7.5376e-01, 1.3169e+00, -5.81e+00, 1.7299e+01, 6.8679e-01, -1.8645e+02, 5.908e+02, -7.8804e+02, 3.9931e+02),
    9: (-2.0892, -3.7679e-01, 7.012e-01, -2.0202e+00, 5.7024e+00, -8.9526e+00, 3.3602e+00, 9.3473e+00, -1.2872e+01, 4.9712e+00),
    10: (-0.43777, 1.5716e-02, 2.7093e-01, -7.4895e-01, 4.6357e-01, 5.2311e+00, -1.6029e+01, 1.9962e+01, -1.1807e+01, 2.7249e+00),
    11: (-1.1849, 1.3774e+00, -5.8205e+00, 1.7397e+01, -3.573e+01, 4.8954e+01, -4.309e+01, 2.3349e+01, -7.1151e+00, 9.3748e-01),
    12: (-3.7456, -1.2852e-01, -1.0935e-01, 3.6722e-01, -4.8239e-01, 3.7329e-01, -1.7792e-01, 5.1188e-02, -8.1462e-03, 5.5023e-04),
    13: (-5.2399, -7.0655e-02, -1.4086e-02, 5.9898e-02, -5.9662e-02, 3.2949e-02, -1.0959e-02, 2.1688e-03, -2.348e-04, 1.0695e-05),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
