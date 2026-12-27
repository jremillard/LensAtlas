"""US12099169B2/embodiment-2: wide-angle lens, 6 elements, 2.169 mm, f/2.2. RayOptics 0.9.12.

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
EPD = 2.169 / 2.2
HALF_FIELD = 57.605

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -2.064, None),  # 1: stop
    (-2.375, 0.643, (1.5444, 55.82)),
    (-6.118, 0.72, None),
    (2.179, 0.353, (1.67, 19.39)),
    (3.056, 0.347, None),  # 5
    (5.317, 0.622, (1.5444, 55.82)),
    (-2.054, 0.06, None),
    (1750.0, 0.35, (1.67, 19.39)),
    (5.671, 0.248, None),
    (-3.071, 0.929, (1.5444, 55.82)),  # 10
    (-0.959, 0.06, None),
    (1.378, 0.407, (1.5661, 37.71)),
    (0.686, 0.744, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-12.614, 6.5366e-02, -2.6382e-02, 9.029e-03, -2.2598e-03, 4.0003e-04, -4.8522e-05, 3.8394e-06, -1.7892e-07, 3.7398e-09),
    3: (-30.0, 1.6228e-01, -9.3561e-02, 4.7435e-02, -1.6296e-02, 2.9192e-03, -1.2412e-04, -4.2341e-05, 6.9901e-06, -3.3336e-07),
    4: (-1.9702, 2.532e-02, -1.2249e-01, 5.7292e-02, 2.7604e-01, -1.1859e+00, 1.9301e+00, -1.6021e+00, 6.8788e-01, -1.2196e-01),
    5: (-0.68996, 5.1863e-02, -6.496e-01, 4.83e+00, -2.3201e+01, 6.9799e+01, -1.3365e+02, 1.591e+02, -1.0746e+02, 3.1564e+01),
    6: (0.0, -1.4939e-02, 2.2085e-01, -1.82e+00, -1.3833e+00, 9.4017e+01, -6.1256e+02, 1.8708e+03, -2.8507e+03, 1.7381e+03),
    7: (-0.067544, -4.7911e-01, 1.7095e+00, -5.7647e+00, 1.4162e+01, -2.8507e+01, 4.7668e+01, -6.3867e+01, 5.5595e+01, -2.2361e+01),
    8: (-30.0, -5.8134e-01, 1.4666e+00, -3.124e+00, 9.1669e-01, 1.5277e+01, -4.7432e+01, 6.8745e+01, -5.1596e+01, 1.6124e+01),
    9: (0.0, -1.835e-01, 1.6883e-01, 1.3934e-01, -9.7914e-01, 1.8045e+00, -1.7985e+00, 1.0455e+00, -3.387e-01, 4.8478e-02),
    10: (0.0, 4.6238e-02, -1.615e-01, 2.7897e-01, 2.1897e-01, -1.2292e+00, 1.6729e+00, -1.123e+00, 3.3809e-01, -5.2043e-02),
    11: (-2.3152, -1.5763e-01, 5.1397e-01, -1.2871e+00, 1.9293e+00, -1.7372e+00, 9.7657e-01, -3.3575e-01, 6.4375e-02, -5.2609e-03),
    12: (-14.044, -9.4774e-02, -5.0916e-02, 7.5931e-02, -3.44e-02, 4.7364e-03, 1.3567e-03, -5.9967e-04, 8.3226e-05, -4.1329e-06),
    13: (-3.6367, -1.4489e-01, 9.1254e-02, -4.6795e-02, 1.7838e-02, -4.8238e-03, 8.7369e-04, -9.9572e-05, 6.4025e-06, -1.7548e-07),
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
