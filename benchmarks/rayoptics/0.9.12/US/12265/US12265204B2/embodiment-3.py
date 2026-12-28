"""US12265204B2/embodiment-3: miniature camera lens, 6 elements, 3.242 mm, f/2.8. RayOptics 0.9.12.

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
EPD = 3.242 / 2.8
HALF_FIELD = 39.2

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.055, None),  # 1: stop
    (2.48, 1.089, (1.5352, 56.09)),
    (-4.38, 0.338, None),
    (-2.105, 0.26, (1.6713, 19.24)),
    (-4.22, 0.02, None),  # 5
    (28.422, 0.333, (1.5579, 41.29)),
    (81.435, 0.167, None),
    (-2.541, 0.26, (1.6713, 19.24)),
    (-6.685, 0.05, None),
    (1.86, 0.512, (1.6068, 27.26)),  # 10
    (-2.884, 0.133, None),
    (1.377, 0.346, (1.6553, 20.66)),
    (0.659, 0.325, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.638, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -2.6296e-02, -3.9509e-01, 7.5393e+00, -8.3851e+01, 5.5108e+02, -2.1976e+03, 5.2069e+03, -6.7238e+03, 3.6341e+03),
    3: (0.0, -2.0253e-01, 2.6531e-01, -2.0171e+00, 9.9696e+00, -3.0998e+01, 6.0575e+01, -7.1382e+01, 4.5656e+01, -1.192e+01),
    4: (0.0, -4.9035e-01, 2.1164e+00, -1.1488e+01, 4.3897e+01, -1.0998e+02, 1.7929e+02, -1.8204e+02, 1.0359e+02, -2.4996e+01),
    5: (0.0, 3.3316e-01, -1.682e+00, 4.0505e+00, -5.826e+00, 4.2834e+00, -4.8289e-01, -1.5425e+00, 1.0113e+00, -1.9487e-01),
    6: (0.0, 9.2529e-01, -4.6646e+00, 1.4055e+01, -2.9266e+01, 4.1545e+01, -3.9349e+01, 2.3255e+01, -7.5562e+00, 1.0041e+00),
    7: (0.0, 2.574e-01, -3.2506e-01, -7.948e-01, 2.7307e+00, -3.9971e+00, 3.3374e+00, -1.6148e+00, 4.0978e-01, -3.9356e-02),
    8: (0.0, -4.4489e-02, 2.5968e+00, -9.3378e+00, 1.8156e+01, -2.315e+01, 1.9677e+01, -1.0608e+01, 3.2648e+00, -4.3707e-01),
    9: (0.0, -4.7331e-01, 1.9938e+00, -4.6214e+00, 6.6245e+00, -6.5301e+00, 4.4126e+00, -1.9028e+00, 4.6512e-01, -4.8958e-02),
    10: (0.0, 2.9164e-02, -2.9932e-01, 4.0257e-01, -3.2913e-01, 1.2069e-01, -7.5677e-03, -6.4704e-03, 1.6418e-03, -1.2512e-04),
    11: (0.0, 7.8932e-01, -1.6826e+00, 2.39e+00, -2.211e+00, 1.3154e+00, -5.0092e-01, 1.1832e-01, -1.5815e-02, 9.1491e-04),
    12: (-6.8788, -3.2347e-01, -3.1616e-02, 2.4282e-01, -1.6662e-01, 5.4994e-02, -9.7429e-03, 8.5668e-04, -2.3397e-05, -9.7164e-07),
    13: (-3.8451, -2.6154e-01, 1.9911e-01, -1.0014e-01, 3.1478e-02, -5.0618e-03, 1.6413e-05, 1.4e-04, -2.183e-05, 1.1021e-06),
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
