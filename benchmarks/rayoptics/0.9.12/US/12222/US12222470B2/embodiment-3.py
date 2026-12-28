"""US12222470B2/embodiment-3: miniature camera lens, 6 elements, 3.364 mm, f/2.74. RayOptics
0.9.12.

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
EPD = 3.364 / 2.74
HALF_FIELD = 38.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.018, None),  # 1: stop
    (1.499, 0.407, (1.5396, 52.34)),
    (6.337, 0.419, None),
    (10.944, 0.3, (1.6713, 19.24)),
    (2.642, 0.116, None),  # 5
    (4.656, 0.411, (1.5352, 56.09)),
    (-51.688, 0.182, None),
    (-1.373, 0.3, (1.6605, 20.17)),
    (-1.761, 0.05, None),
    (3.966, 0.534, (1.5352, 56.09)),  # 10
    (-10.878, 0.05, None),
    (0.994, 0.442, (1.5603, 39.39)),
    (0.717, 0.363, None),
    (0.0, 0.21, (1.5163, 64.14)),
    (0.0, 0.651, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.0, -4.9978e-03, -1.1522e-01, 1.9725e+00, -2.2989e+01, 1.523e+02, -6.0921e+02, 1.4457e+03, -1.876e+03, 1.0244e+03),
    3: (0.0, -5.37e-02, -5.0508e-02, 7.7696e-03, -2.6063e+00, 1.9313e+01, -7.5052e+01, 1.6223e+02, -1.8769e+02, 9.081e+01),
    4: (0.0, -1.8185e-01, 1.8856e-01, -2.3859e+00, 1.3054e+01, -4.5558e+01, 9.7682e+01, -1.2557e+02, 8.8571e+01, -2.5974e+01),
    5: (0.0, -1.7273e-01, 6.1433e-01, -3.1644e+00, 1.0658e+01, -2.2902e+01, 3.1142e+01, -2.5965e+01, 1.211e+01, -2.4048e+00),
    6: (0.0, -1.6994e-01, 4.8704e-01, -1.6443e+00, 2.9456e+00, -1.9003e+00, -1.7961e+00, 3.9291e+00, -2.5215e+00, 5.6583e-01),
    7: (0.0, -1.7496e-01, 4.8987e-01, -1.4075e+00, 2.4091e+00, -2.2558e+00, 5.903e-01, 9.3733e-01, -9.0841e-01, 2.4384e-01),
    8: (-0.11602, -2.4015e-01, 2.2359e+00, -7.4717e+00, 1.6943e+01, -2.543e+01, 2.4686e+01, -1.4792e+01, 4.9498e+00, -7.0577e-01),
    9: (0.12408, -4.0843e-01, 1.7491e+00, -4.5168e+00, 7.9973e+00, -9.2257e+00, 6.8336e+00, -3.1179e+00, 7.9458e-01, -8.6587e-02),
    10: (2.6269, 1.9399e-01, -4.637e-01, 4.7305e-01, -2.3382e-01, -1.4183e-02, 6.9971e-02, -3.1107e-02, 5.8201e-03, -4.1292e-04),
    11: (16.585, 4.9335e-01, -1.1398e+00, 1.5097e+00, -1.2408e+00, 6.5019e-01, -2.1857e-01, 4.5686e-02, -5.3984e-03, 2.7489e-04),
    12: (-2.8085, -3.4166e-01, -3.1026e-02, 2.4297e-01, -1.6661e-01, 5.4933e-02, -9.7335e-03, 8.5567e-04, -2.2573e-05, -8.2424e-07),
    13: (-3.1562, -2.8641e-01, 2.0302e-01, -1.0017e-01, 3.1322e-02, -5.08e-03, 1.855e-05, 1.4e-04, -2.1738e-05, 1.0786e-06),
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
