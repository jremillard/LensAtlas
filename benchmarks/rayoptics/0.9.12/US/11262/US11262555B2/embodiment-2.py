"""US11262555B2/embodiment-2: miniature camera lens, 7 elements, 5.68 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.68 / 1.6
HALF_FIELD = 38.515

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.747, None),  # 1: stop
    (2.566, 0.994, (1.5444, 55.82)),
    (9.737, 0.093, None),
    (4.256, 0.25, (1.67, 19.39)),
    (3.152, 0.716, None),  # 5
    (46.743, 0.371, (1.67, 19.39)),
    (9.812, 0.101, None),
    (16.82, 0.673, (1.5444, 55.82)),
    (-18.146, 0.297, None),
    (9.621, 0.435, (1.5878, 30.79)),  # 10
    (7.697, 0.261, None),
    (2.309, 0.489, (1.5444, 55.82)),
    (8.696, 0.919, None),
    (-6.663, 0.605, (1.5427, 55.79)),
    (3.528, 0.351, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.086552, 1.7861e-05, 2.0606e-03, -2.0934e-03, 9.4474e-04, 3.3748e-04, -5.5952e-04, 2.5562e-04, -5.3833e-05, 4.4498e-06),
    3: (-21.154, -4.9628e-02, 5.9491e-02, -4.3718e-02, 2.1318e-02, -6.1799e-03, 5.9571e-04, 2.1761e-04, -7.6525e-05, 7.5007e-06),
    4: (-17.441, -6.327e-02, 6.2824e-02, -2.5492e-02, -8.4762e-03, 1.9035e-02, -1.2551e-02, 4.4463e-03, -8.4161e-04, 6.7154e-05),
    5: (-4.5584, -3.2967e-02, 2.433e-02, 1.9526e-02, -5.4467e-02, 5.6838e-02, -3.448e-02, 1.2606e-02, -2.5745e-03, 2.2727e-04),
    6: (30.0, -4.677e-02, 7.3357e-03, -1.1053e-02, 3.2494e-03, 3.4758e-03, -4.8262e-03, 2.3373e-03, -5.0631e-04, 4.1734e-05),
    7: (-12.577, -3.6221e-02, -2.2075e-02, 3.737e-02, -4.0396e-02, 3.0441e-02, -1.5496e-02, 4.9098e-03, -8.5693e-04, 6.2833e-05),
    8: (28.71, -5.9791e-03, -2.2174e-02, 1.4061e-02, 2.7561e-03, -6.3159e-03, 2.9851e-03, -6.8545e-04, 7.963e-05, -3.7633e-06),
    9: (24.621, 1.789e-04, -2.7835e-02, 2.3352e-02, -1.5863e-02, 8.4752e-03, -2.894e-03, 5.7107e-04, -5.8631e-05, 2.3549e-06),
    10: (12.001, -1.5694e-02, 7.5495e-03, -6.0921e-03, 2.0608e-03, -6.1769e-04, 1.9995e-04, -4.6139e-05, 5.5803e-06, -2.6197e-07),
    11: (6.3626, -9.571e-02, 5.3041e-02, -1.9843e-02, 4.5058e-03, -6.8876e-04, 9.1252e-05, -1.1261e-05, 9.2462e-07, -3.2212e-08),
    12: (-3.3381, -1.0643e-02, -3.392e-03, -1.0737e-03, 4.8953e-04, -6.2443e-05, -4.1894e-06, 2.0792e-06, -2.046e-07, 6.5499e-09),
    13: (1.0904, 7.2237e-02, -4.6258e-02, 1.4031e-02, -2.9193e-03, 4.2891e-04, -4.33e-05, 2.831e-06, -1.0663e-07, 1.7353e-09),
    14: (-22.502, -4.5772e-02, 8.2055e-03, -1.9504e-05, -1.8049e-04, 3.0758e-05, -2.6801e-06, 1.3501e-07, -3.7226e-09, 4.3461e-11),
    15: (-8.9934, -3.2257e-02, 7.3398e-03, -1.3407e-03, 1.806e-04, -1.7643e-05, 1.2105e-06, -5.4284e-08, 1.4053e-09, -1.5743e-11),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
