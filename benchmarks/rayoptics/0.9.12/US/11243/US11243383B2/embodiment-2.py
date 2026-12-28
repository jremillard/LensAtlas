"""US11243383B2/embodiment-2: miniature camera lens, 7 elements, 5.645 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.645 / 1.6
HALF_FIELD = 38.585

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.706, None),  # 1: stop
    (2.621, 0.955, (1.5444, 55.82)),
    (9.484, 0.112, None),
    (4.201, 0.25, (1.67, 19.39)),
    (3.223, 0.69, None),  # 5
    (59.077, 0.369, (1.67, 19.39)),
    (7.394, 0.049, None),
    (11.513, 0.795, (1.5444, 55.82)),
    (-15.941, 0.322, None),
    (9.405, 0.461, (1.6153, 25.94)),  # 10
    (9.222, 0.269, None),
    (2.045, 0.495, (1.5444, 55.82)),
    (4.321, 1.209, None),
    (-5.664, 0.284, (1.5661, 37.71)),
    (5.042, 0.288, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.082093, -5.9985e-04, 3.7326e-03, -5.0368e-03, 4.2063e-03, -1.9619e-03, 4.5185e-04, -1.3259e-05, -1.4279e-05, 1.9648e-06),
    3: (-19.15, -3.4377e-02, 3.3966e-02, -2.0297e-02, 7.3484e-03, -9.6954e-04, -4.1936e-04, 2.3363e-04, -4.6471e-05, 3.67e-06),
    4: (-16.504, -4.4423e-02, 3.3187e-02, -3.6049e-03, -1.5619e-02, 1.6975e-02, -9.302e-03, 2.9927e-03, -5.3464e-04, 4.1515e-05),
    5: (-4.8728, -2.5628e-02, 1.4126e-02, 1.721e-02, -3.6599e-02, 3.4287e-02, -1.9455e-02, 6.8048e-03, -1.3514e-03, 1.1749e-04),
    6: (-13.464, -4.7228e-02, 8.4424e-03, -1.1891e-02, 7.595e-03, -4.1606e-03, 1.8175e-03, -7.47e-04, 2.1605e-04, -2.5799e-05),
    7: (-27.201, -2.1391e-02, -3.3292e-02, 4.0572e-02, -3.5377e-02, 2.2973e-02, -1.0552e-02, 3.092e-03, -5.0346e-04, 3.4527e-05),
    8: (17.819, 5.6434e-03, -3.4647e-02, 2.4373e-02, -5.2239e-03, -1.8945e-03, 1.4152e-03, -3.4826e-04, 3.984e-05, -1.7855e-06),
    9: (-21.022, -1.3684e-02, 3.1714e-03, -8.8854e-03, 6.6773e-03, -2.5145e-03, 6.695e-04, -1.473e-04, 2.2114e-05, -1.4372e-06),
    10: (11.47, -3.4193e-02, 3.3143e-02, -2.4412e-02, 1.0485e-02, -3.2416e-03, 7.4769e-04, -1.1894e-04, 1.1073e-05, -4.3844e-07),
    11: (8.8989, -1.0598e-01, 7.0334e-02, -3.1042e-02, 8.4953e-03, -1.522e-03, 1.8992e-04, -1.6768e-05, 9.5458e-07, -2.5863e-08),
    12: (-3.2981, -1.3248e-02, 1.7144e-03, -5.7895e-03, 2.4939e-03, -5.9546e-04, 8.9412e-05, -8.0316e-06, 3.8789e-07, -7.7073e-09),
    13: (-2.0236, 6.7775e-02, -4.8042e-02, 1.4858e-02, -2.9844e-03, 4.1441e-04, -3.9437e-05, 2.4403e-06, -8.7891e-08, 1.3925e-09),
    14: (-26.82, -4.784e-02, 7.3481e-03, 9.2662e-04, -4.3324e-04, 6.3929e-05, -5.1526e-06, 2.4216e-07, -6.2446e-09, 6.8398e-11),
    15: (-13.97, -3.083e-02, 3.6058e-03, 2.8091e-04, -2.0527e-04, 3.7307e-05, -3.4908e-06, 1.8218e-07, -5.0335e-09, 5.7408e-11),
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
