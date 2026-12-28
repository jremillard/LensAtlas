"""US10830998B2/embodiment-3: miniature camera lens, 5 elements, 3.56 mm, f/2.13. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.56 / 2.13
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (1.828, 0.64, (1.5439, 56)),
    (-54.691, 0.099, None),
    (-35.277, 0.292, (1.6613, 20.4)),
    (6.949, 0.819, None),  # 5
    (-18.634, 0.982, (1.5439, 56)),
    (-1.331, 0.101, None),
    (13.093, 0.319, (1.5346, 56.2)),
    (2.105, 0.509, None),
    (0.0, 0.27, (1.60176, 30.8)),  # 10
    (2.069, 0.527, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A20
    2: (-0.3235, -3.6517e-03, -1.706e-02, -1.7544e-03, -1.5491e-02, -1.4575e-02, 1.9754e-03, -1.4028e-02, -2.1457e-02, -3.7177e-03, -2.8293e-03, 4.6498e-03, 1.8758e-04, -3.4033e-03, -6.1213e-04, -8.4593e-03, 4.7718e-03, -3.1031e-03, 1.1754e-02),
    3: (0.0, 3.4959e-03, -7.1909e-02, -3.2646e-02, -3.5137e-02, -1.0286e-02, 2.6137e-02, 1.1472e-02, -9.0119e-03, -5.3777e-03, -5.9039e-03, -1.9201e-02, -1.8349e-03, 4.3194e-03, 2.2911e-02, 1.8826e-02, 1.6076e-02, -2.196e-03, -3.6342e-02),
    4: (0.0, 9.1319e-03, 1.6249e-02, 1.3456e-02, 1.3373e-03, -2.2015e-02, -9.9831e-03, 7.4084e-03, 7.8781e-03, 7.8579e-03, 1.0108e-02, 1.2522e-02, 3.5196e-03, 4.942e-03, -3.7654e-03, 1.1973e-03, -7.0176e-03, -7.7241e-03, 2.2587e-03),
    5: (-0.074767, 1.016e-02, 8.4412e-02, 4.8676e-02, 2.8424e-03, -2.066e-02, -4.6266e-03, 4.5227e-03, 4.6719e-03, 1.6253e-03, -2.2937e-03, 4.1651e-03, 1.3227e-03, -5.6559e-04, 5.4208e-03, 5.989e-03, 3.1307e-03, -2.8299e-03, -1.0096e-02),
    6: (0.0, -1.6879e-02, -2.1114e-02, -2.2275e-03, 1.6175e-03, 1.6132e-03, -1.7685e-03, 2.4002e-03, -5.2074e-04, -1.9984e-04, -6.968e-05, 8.5472e-05, 1.2172e-04, -5.9006e-05, -2.5193e-05, -7.614e-06, 7.9453e-06, 1.3656e-05, -3.235e-06),
    7: (-2.8881, -4.5392e-02, -1.0048e-02, -5.9563e-03, -5.0175e-04, 3.6464e-03, -6.3119e-04, -4.5998e-04, 2.3298e-04, 1.473e-04, 2.1656e-04, 1.0043e-04, 7.2934e-07, 1.6861e-05, -1.0007e-05, -5.8601e-06, -3.031e-06, 1.7539e-07, -1.1121e-06),
    8: (0.0, -4.5994e-02, -6.3021e-02, -1.2166e-03, 1.2461e-02, -7.9719e-03, 2.8232e-03, 1.1701e-03, 9.1213e-04, -8.3831e-04, 1.6082e-06, 1.3917e-04, -1.6581e-05, -2.8479e-05, 1.4669e-05, -1.1209e-05, 5.6089e-07, 3.1847e-06, -8.7551e-07),
    9: (-4.3332, 1.3829e-02, -3.779e-02, 8.3066e-04, 2.6434e-03, 7.7108e-04, 1.4175e-04, -1.4231e-04, -3.5428e-05, -1.779e-05, 8.1171e-06, 1.503e-06, -8.0596e-08, -1.8485e-07, -1.3518e-09, -3.0976e-09, -4.7272e-10, -1.4167e-09, 8.2341e-10),
    11: (-8.3376, -1.526e-02, -1.7808e-02, 2.6282e-03, 7.1056e-05, 2.2719e-04, -6.8108e-05, -3.2351e-06, -3.4162e-06, 1.0263e-06, -2.8344e-07, 5.077e-07, 5.4455e-08, 2.46e-09, -3.0817e-09, -3.1073e-09, -2.6231e-10, -1.5014e-10, -7.1136e-11),
}  # fmt: skip

ELEMENTS = {5: 10}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
