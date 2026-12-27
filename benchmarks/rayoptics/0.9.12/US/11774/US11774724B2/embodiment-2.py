"""US11774724B2/embodiment-2: miniature camera lens, 9 elements, 7.284 mm, f/1.95. RayOptics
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
EPD = 7.284 / 1.95
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.388, None),  # 1: stop
    (3.795, 0.314, (1.5444, 55.82)),
    (4.267, 0.085, None),
    (4.303, 0.818, (1.5444, 55.82)),
    (-69.906, 0.094, None),  # 5
    (5.272, 0.246, (1.661, 20.53)),
    (3.449, 0.943, None),
    (-39.228, 1.154, (1.5444, 55.82)),
    (-5.257, 0.049, None),
    (-9.836, 0.222, (1.5835, 30.27)),  # 10
    (61.153, 0.324, None),
    (-17.8, 0.827, (1.5444, 55.82)),
    (-14.044, 0.092, None),
    (6.028, 1.42, (1.5444, 55.82)),
    (9.318, 0.331, None),  # 15
    (5.526, 0.479, (1.5661, 37.71)),
    (6.467, 0.911, None),
    (4.568, 0.303, (1.5444, 55.82)),
    (2.075, 0.525, None),
    (0.0, 0.21, (1.5168, 64.17)),  # 20
    (0.0, 0.316, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.73759, 1.1691e-03, -1.1617e-03, -2.2561e-03, 3.8448e-03, -2.8103e-03, 1.1631e-03, -2.8154e-04, 3.7353e-05, -2.1248e-06),
    3: (-1.0073, 2.7254e-03, -1.2295e-02, 3.5837e-03, 3.7891e-03, -4.456e-03, 2.1961e-03, -5.8869e-04, 8.4105e-05, -5.0683e-06),
    4: (2.4377, -2.5398e-03, -1.1133e-02, 3.2933e-03, 2.3953e-03, -3.0792e-03, 1.5376e-03, -4.115e-04, 5.806e-05, -3.3937e-06),
    5: (-99.0, -5.7495e-03, 4.4021e-03, -3.5257e-03, 1.5019e-03, -4.1431e-04, 6.277e-05, 2.4633e-06, -2.8359e-06, 3.6704e-07),
    6: (-14.805, -1.5017e-02, 1.0614e-02, -3.309e-03, -5.0183e-04, 9.4167e-04, -3.9129e-04, 8.1909e-05, -8.884e-06, 4.0434e-07),
    7: (-6.0216, -7.2265e-03, 7.4799e-03, -1.588e-03, -8.1787e-04, 8.4279e-04, -3.1564e-04, 6.32e-05, -6.7665e-06, 3.1183e-07),
    8: (26.023, -7.8334e-03, 8.7894e-05, -1.5909e-03, 1.244e-03, -6.5096e-04, 2.0417e-04, -3.4177e-05, 2.566e-06, -3.5497e-08),
    9: (3.5633, 1.7353e-02, -2.9501e-02, 1.8476e-02, -7.5047e-03, 2.1146e-03, -4.1581e-04, 5.5703e-05, -4.6425e-06, 1.8291e-07),
    10: (-27.49, -1.7815e-03, -2.5189e-02, 1.8047e-02, -6.3498e-03, 1.3417e-03, -1.6743e-04, 1.0049e-05, -1.1435e-08, -1.9459e-08),
    11: (92.843, -2.3139e-02, -1.4586e-04, 2.7327e-03, -8.5909e-04, 1.4589e-04, -1.7098e-05, 1.3431e-06, -5.2812e-08, 4.0793e-10),
    12: (24.464, 3.2633e-03, -3.5474e-03, 1.9918e-03, -9.9959e-04, 3.5794e-04, -7.8223e-05, 9.878e-06, -6.6198e-07, 1.8173e-08),
    13: (17.979, -3.5494e-04, -1.1747e-03, 1.694e-03, -1.0057e-03, 3.1034e-04, -5.4881e-05, 5.6164e-06, -3.0958e-07, 7.1368e-09),
    14: (-2.536, -8.8436e-03, -9.5831e-05, 4.3697e-04, -3.2948e-04, 1.0417e-04, -1.8483e-05, 1.934e-06, -1.1461e-07, 3.0145e-09),
    15: (-40.971, 9.0479e-03, -1.6935e-03, -7.1448e-05, 5.9084e-05, -9.4538e-06, 8.0017e-07, -3.8844e-08, 1.0188e-09, -1.1229e-11),
    16: (0.2237, -2.7271e-03, -1.5241e-03, -8.7724e-05, 8.4256e-05, -1.453e-05, 1.2746e-06, -6.2737e-08, 1.6488e-09, -1.8064e-11),
    17: (-20.253, 1.1861e-02, -5.4267e-03, 8.4222e-04, -7.9769e-05, 4.8284e-06, -1.7626e-07, 3.4209e-09, -2.3265e-11, -1.0825e-13),
    18: (-66.04, -4.0996e-02, 7.8291e-03, -1.1717e-03, 1.2781e-04, -8.9703e-06, 3.9271e-07, -1.0411e-08, 1.5345e-10, -9.6775e-13),
    19: (-9.3333, -1.8939e-02, 2.8736e-03, -3.328e-04, 2.9377e-05, -1.8424e-06, 7.701e-08, -2.0069e-09, 2.9313e-11, -1.8306e-13),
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
