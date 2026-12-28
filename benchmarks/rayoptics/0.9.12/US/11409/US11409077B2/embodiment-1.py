"""US11409077B2/embodiment-1: miniature camera lens, 8 elements, 3.894 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 3.894 / 1.9
HALF_FIELD = 35.05

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.281, None),  # 1: stop
    (2.005, 0.351, (1.545, 55.81)),
    (2.459, 0.03, None),
    (2.3, 0.22, (1.639, 23.5)),
    (1.54, 0.03, None),  # 5
    (1.519, 0.506, (1.545, 55.81)),
    (7.427, 0.28, None),
    (-11.458, 0.284, (1.5661, 37.71)),
    (-6.08, 0.379, None),
    (-12.695, 0.453, (1.545, 55.81)),  # 10
    (-10.684, 0.071, None),
    (-2.083, 0.299, (1.639, 23.5)),
    (-5.252, 0.064, None),
    (2.061, 0.949, (1.545, 55.81)),
    (-8.325, 0.524, None),  # 15
    (16.299, 0.22, (1.5346, 55.69)),
    (1.395, 0.311, None),
    (0.0, 0.23, (1.5168, 64.17)),
    (0.0, 0.067, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.093364, -2.3625e-03, -6.8616e-02, 5.2759e-01, -1.8994e+00, 4.0042e+00, -5.1572e+00, 4.0058e+00, -1.7257e+00, 3.1703e-01),
    3: (-19.947, -2.6696e-01, 2.1581e+00, -8.4501e+00, 1.8971e+01, -2.5603e+01, 2.0364e+01, -8.4379e+00, 1.0394e+00, 2.2539e-01),
    4: (-17.6, -3.2573e-01, 2.7317e+00, -1.139e+01, 2.7816e+01, -4.2471e+01, 4.0974e+01, -2.4087e+01, 7.7644e+00, -1.0242e+00),
    5: (-12.022, -1.5874e-01, 2.6609e+00, -1.3274e+01, 3.7505e+01, -6.6374e+01, 7.4969e+01, -5.2516e+01, 2.0794e+01, -3.5547e+00),
    6: (-9.3851, -1.5424e-01, 2.151e+00, -1.0222e+01, 2.7877e+01, -4.7853e+01, 5.2441e+01, -3.5592e+01, 1.363e+01, -2.2492e+00),
    7: (-48.57, -3.458e-02, -1.0864e-02, 1.6702e-02, -2.2312e-01, 7.3525e-01, -1.2591e+00, 1.2259e+00, -6.3355e-01, 1.347e-01),
    8: (91.858, -1.099e-01, -2.1267e-02, 7.0583e-02, -2.5037e-01, 5.4368e-01, -5.9994e-01, 3.5484e-01, -1.0315e-01, 1.0566e-02),
    9: (11.159, -1.1375e-01, 2.2164e-02, -9.1515e-02, 2.9433e-01, -5.7109e-01, 7.4673e-01, -6.1206e-01, 2.753e-01, -5.1397e-02),
    10: (97.228, -1.238e-01, -5.5806e-02, 3.458e-01, -9.6632e-01, 1.5303e+00, -1.4351e+00, 7.7703e-01, -2.27e-01, 2.8976e-02),
    11: (57.016, -1.3098e-01, -3.3167e-01, 9.2926e-01, -1.4824e+00, 1.746e+00, -1.5179e+00, 8.7429e-01, -2.8833e-01, 4.0768e-02),
    12: (1.1263, 1.1866e-01, -5.3566e-01, 1.1927e+00, -1.6274e+00, 1.6234e+00, -1.258e+00, 6.9555e-01, -2.2865e-01, 3.2393e-02),
    13: (-5.2863, -7.4526e-02, -3.3578e-02, 1.6635e-01, -1.9381e-01, 1.1866e-01, -4.4264e-02, 1.162e-02, -2.2595e-03, 2.3761e-04),
    14: (-8.7304, -8.2745e-02, 6.7386e-02, -1.4228e-01, 1.9529e-01, -1.6232e-01, 8.2868e-02, -2.5795e-02, 4.5051e-03, -3.3624e-04),
    15: (-93.732, 7.2105e-02, -1.1204e-01, 4.0393e-02, 1.3233e-02, -1.9211e-02, 8.405e-03, -1.9134e-03, 2.301e-04, -1.1617e-05),
    16: (-26.52, -2.7105e-01, 4.6591e-02, 8.0582e-02, -6.9531e-02, 2.8268e-02, -6.6992e-03, 9.3872e-04, -7.2127e-05, 2.3443e-06),
    17: (-3.84, -1.9561e-01, 1.0499e-01, -2.789e-02, 2.4085e-03, 6.8366e-04, -2.3477e-04, 3.0114e-05, -1.8195e-06, 4.2017e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
