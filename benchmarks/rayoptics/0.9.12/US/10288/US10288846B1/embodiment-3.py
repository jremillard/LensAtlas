"""US10288846B1/embodiment-3: miniature camera lens, 7 elements, 3.887 mm, f/2.15. RayOptics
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
EPD = 3.887 / 2.15
HALF_FIELD = 37.48

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.0, None),  # 1: stop
    (2.988, 0.24, (1.6355, 23.97)),
    (1.421, 0.04, None),
    (1.822, 0.454, (1.5352, 56.09)),
    (11.964, 0.06, None),  # 5
    (12.369, 0.323, (1.882, 37.22)),
    (-12.975, 0.302, None),
    (2.151, 0.256, (1.6509, 21.52)),
    (2.298, 1.241, None),
    (-4.035, 0.468, (1.8014, 45.45)),  # 10
    (-1.595, 0.03, None),
    (22.424, 0.606, (1.5346, 56.07)),
    (9.508, 0.05, None),
    (4.43, 0.3, (1.6613, 20.37)),
    (1.381, 0.6, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-15.249, -8.2793e-02, -1.4681e-03, 3.1922e-02, -2.5135e-02, 6.0312e-04, 5.4351e-03, -1.9429e-03),
    3: (-4.9578, -6.9854e-02, -1.1777e-02, 3.5611e-02, 1.576e-03, -1.2376e-02, -6.9444e-03, -1.2312e-03),
    4: (0.2756, -1.3705e-01, 6.081e-02, 7.4908e-04, -7.2939e-03, 6.5481e-03, -4.3677e-03, -2.417e-03),
    5: (-117.39, -7.5368e-02, 3.6351e-02, -3.4356e-03, 4.1626e-03, -7.8634e-03, 1.8061e-03, 4.0527e-03),
    6: (51.497, -2.9222e-02, 9.1631e-03, 2.8767e-03, -4.7644e-03, -5.0301e-03, -1.0988e-03, 5.7284e-04),
    7: (0.0, -2.598e-02, 3.0723e-02, -8.4043e-03, -5.9931e-04, -1.2219e-03, -1.9774e-03, -3.5789e-04),
    8: (0.20342, -1.1972e-01, 3.1322e-02, -1.0296e-02, 6.7763e-03, -2.9094e-03, 2.1604e-05, -4.7593e-04),
    9: (0.25511, -8.765e-02, 3.6249e-03, 5.0902e-04, 2.0499e-03, -4.2015e-04, -8.0458e-04, -7.4815e-05),
    10: (4.9663, 1.6144e-02, 2.1959e-02, -5.2364e-03, -3.0898e-04, 5.0741e-05, 5.9548e-05, -1.217e-05),
    11: (-4.704, -3.4686e-02, 3.3817e-02, -4.3144e-03, -6.6203e-04, 7.6596e-06, -3.9607e-06, 5.0425e-06),
    12: (81.331, -1.8553e-02, 2.6755e-03, 2.2017e-04, 1.0834e-05, -3.3074e-05, 3.8782e-06, -6.1699e-09),
    13: (3.9125, -1.3858e-02, -2.9112e-03, 1.0227e-04, -2.5156e-05, 3.1205e-06, -6.7611e-07, 1.8019e-07),
    14: (-11.912, -3.233e-02, -7.1948e-04, 3.1181e-04, 1.3086e-05, -2.0875e-06, -7.4231e-08, 1.0077e-08),
    15: (-4.5617, -3.7082e-02, 5.6521e-03, -3.5437e-04, -3.2983e-06, 7.6841e-07, 3.1455e-08, -6.1926e-09),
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
