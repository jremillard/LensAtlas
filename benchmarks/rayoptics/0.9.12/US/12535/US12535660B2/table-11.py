"""US12535660B2/table-11: wide-angle lens, 7 elements, 3.543 mm, f/1.9696. RayOptics 0.9.12.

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
EPD = 3.543 / 1.9696
HALF_FIELD = 55.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.5, 0.4035, (1.5458, 56)),  # 1
    (18.2164, 0.0995, None),
    (1.447, 0.4181, (1.5458, 56)),
    (2.1002, 0.4264, None),
    (0.0, 0.0279, None),  # 5: stop
    (10.0069, 0.9785, (1.5458, 56)),
    (-2.4305, 0.3657, None),
    (-4.6126, 0.33, (1.6769, 19.2)),
    (-890.7, 0.145, None),
    (-3.3577, 1.119, (1.5458, 56)),  # 10
    (-1.0934, 0.03, None),
    (1.6129, 0.46, (1.5699, 37.4)),
    (0.8753, 0.6367, None),
    (8.1504, 0.5, (1.5458, 56)),
    (3.7755, 0.2888, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.69, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-75.8597, 1.285e-01, -1.184e-01, 9.88e-02, -6.69e-02, 3.57e-02, -1.48e-02, 4.8e-03, -1.2e-03, 2e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (75.4758, 3.226e-01, -7.427e-01, 1.323e+00, -1.9503e+00, 2.2753e+00, -2.0444e+00, 1.3995e+00, -7.248e-01, 2.81e-01, -8.01e-02, 1.63e-02, -2.2e-03, 2e-04, 0.0),
    3: (-3.7953, 2.451e-01, -6.249e-01, 1.2809e+00, -2.2569e+00, 2.8681e+00, -2.5236e+00, 1.5574e+00, -6.818e-01, 2.12e-01, -4.63e-02, 6.9e-03, -7e-04, 0.0, 0.0),
    4: (3.2739, 5.6e-03, -8.8e-03, -1.077e-01, -3.07e-02, 4.758e-01, -7.5e-01, 4.638e-01, 5.43e-02, -2.781e-01, 1.977e-01, -7.29e-02, 1.54e-02, -1.8e-03, 1e-04),
    6: (85.6148, -1.25e-02, -1.56e-02, 3.2e-02, -1.201e-01, 1.559e-01, -1.07e-01, 4.57e-02, -1.31e-02, 2.6e-03, -3e-04, 0.0, 0.0, 0.0, 0.0),
    7: (1.4355, -7.06e-02, -1.193e-01, 1.2783e+00, -7.0302e+00, 2.42571e+01, -5.5168e+01, 8.28134e+01, -7.79338e+01, 3.61013e+01, 8.2401e+00, -2.34488e+01, 1.50081e+01, -4.5698e+00, 5.67e-01),
    8: (6.266, -2.647e-01, 5.427e-01, -3.5107e+00, 1.63515e+01, -4.93148e+01, 1.016907e+02, -1.482555e+02, 1.553042e+02, -1.172393e+02, 6.31365e+01, -2.36183e+01, 5.8208e+00, -8.484e-01, 5.53e-02),
    9: (99.0, -1.059e-01, -1.77e-02, -3.68e-01, 1.925e+00, -4.0832e+00, 5.2128e+00, -4.4839e+00, 2.7138e+00, -1.1714e+00, 3.585e-01, -7.59e-02, 1.06e-02, -9e-04, 0.0),
    10: (-33.7649, 7.71e-02, -3.004e-01, 2.001e-01, 5.297e-01, -1.3215e+00, 1.4408e+00, -9.52e-01, 4.091e-01, -1.139e-01, 1.89e-02, -1.3e-03, -1e-04, 0.0, 0.0),
    11: (-1.096, 1.908e-01, -3.521e-01, 5.635e-01, -7.04e-01, 6.525e-01, -4.349e-01, 2.067e-01, -7e-02, 1.69e-02, -2.9e-03, 3e-04, 0.0, 0.0, 0.0),
    12: (-2.2665, -2.121e-01, 1.663e-01, -8.9e-02, 3.06e-02, -7e-03, 1.1e-03, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-4.3538, -1.194e-01, 1.143e-01, -6.52e-02, 2.4e-02, -6.1e-03, 1.1e-03, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-7.0057, -7.82e-02, 4.64e-02, -1.37e-02, 2.3e-03, -2e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-19.6569, -9.2e-03, 9e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
