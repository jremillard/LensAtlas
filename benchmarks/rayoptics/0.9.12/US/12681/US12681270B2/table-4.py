"""US12681270B2/table-4: wide-angle lens, 7 elements, 1.357 mm, f/2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 1.357 / 2
HALF_FIELD = 71.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (16.6058, 0.3138, (1.5463, 55.9861)),  # 1: stop
    (1.0213, 0.5697, None),
    (2.575, 0.8296, (1.6563, 21.5228)),
    (16.838, 0.454, None),
    (-3.7842, 0.3863, (1.5463, 55.9861)),  # 5
    (-2.1047, 0.0873, None),
    (4.5894, 1.0181, (1.5463, 55.9861)),
    (-1.0195, 0.1101, None),
    (-1.4672, 0.2858, (1.6499, 22.4774)),
    (3.6638, 0.1173, None),  # 10
    (-25.9375, 0.6624, (1.5463, 55.9861)),
    (-1.4121, 0.0611, None),
    (1.9601, 0.7464, (1.5463, 55.9861)),
    (2.43, 0.4221, None),
    (0.0, 0.21, (1.5183, 64.1664)),  # 15
    (0.0, 0.5152, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    1: (5.7593, 1.304e-03, 2.52e-04, -1.663e-05, 5.055e-08, 2.762e-09, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-0.9491, -7.015e-02, -3.08e-03, 9.631e-02, -1.862e-01, 2.079e-01, -1.412e-01, 5.856e-02, -1.446e-02, 1.949e-03, -1.102e-04),
    3: (0.3634, -5.128e-02, 4.046e-02, 1.918e-03, -2.817e-02, 3.976e-02, -3.426e-02, 1.797e-02, -5.489e-03, 8.962e-04, -6.061e-05),
    4: (-41.6851, 4.612e-02, 8.374e-02, -8.167e-02, 3.965e-02, 4.789e-05, -9.459e-04, -4.635e-05, 0.0, 0.0, 0.0),
    5: (9.2231, 3.969e-02, -9.866e-02, 4.328e-01, -1.249e+00, 3.06e+00, -5.343e+00, 6.034e+00, -4.142e+00, 1.567e+00, -2.498e-01),
    6: (-13.6914, 1.555e-02, -3.218e-01, 1.655e+00, -4.444e+00, 7.218e+00, -7.488e+00, 5.645e+00, -3.782e+00, 2.064e+00, -5.457e-01),
    7: (20.7521, 1.49e-01, -4.163e-02, -1.546e+00, 6.772e+00, -1.241e+01, -8.17e-01, 4.662e+01, -8.675e+01, 6.915e+01, -2.124e+01),
    8: (-1.419, 3.133e-01, -9.965e-01, 4.011e+00, -1.413e+01, 3.026e+01, -4.076e+01, 3.517e+01, -1.894e+01, 5.82e+00, -7.81e-01),
    9: (-1.3091, -1.61e-01, 1.393e+00, -6.059e+00, 1.937e+01, -4.881e+01, 8.36e+01, -9.082e+01, 5.914e+01, -2.079e+01, 2.988e+00),
    10: (-1.4678, -6.04e-01, 1.55e+00, -2.681e+00, 3.291e+00, -3.001e+00, 2.036e+00, -9.848e-01, 3.146e-01, -5.857e-02, 4.774e-03),
    11: (72.9444, -1.413e-01, 3.767e-01, -4.364e-01, 2.522e-01, -5.41e-02, -1.481e-02, 5.87e-03, 4.19e-03, -2.732e-03, 4.507e-04),
    12: (-0.3384, 1.065e-01, 1.213e-02, -1.21e-02, 2.961e-04, 1.208e-03, 6.347e-05, 1.36e-05, 7.385e-07, 1.887e-07, 0.0),
    13: (-0.303, -6.628e-02, -1.835e-02, 1.043e-02, -2.211e-03, -2.448e-04, 8.491e-05, 3.283e-07, 0.0, 0.0, 0.0),
    14: (-0.1011, -3.49e-02, -1.746e-02, 9.173e-03, -2.292e-03, 2.777e-04, -1.387e-05, -8.031e-08, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 11, 7: 13}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
