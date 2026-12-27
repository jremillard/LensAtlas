"""US11287616B2/embodiment-2: miniature camera lens, 7 elements, 5.495 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.495 / 1.6
HALF_FIELD = 39.4

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.606, None),  # 1: stop
    (2.432, 0.988, (1.5444, 55.82)),
    (13.198, 0.12, None),
    (8.472, 0.25, (1.67, 19.39)),
    (4.448, 0.67, None),  # 5
    (32.282, 0.351, (1.67, 19.39)),
    (33.769, 0.112, None),
    (-9.527, 0.573, (1.5444, 55.82)),
    (-9.993, 0.301, None),
    (9.056, 0.54, (1.5444, 55.82)),  # 10
    (9.413, 0.304, None),
    (2.595, 0.514, (1.5444, 55.82)),
    (22.541, 0.605, None),
    (-24.13, 0.617, (1.5346, 55.69)),
    (2.32, 0.455, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.080277, 9.1677e-05, 4.3339e-03, -7.6576e-03, 8.4947e-03, -5.958e-03, 2.5935e-03, -6.8051e-04, 9.59e-05, -5.6209e-06),
    3: (-29.42, -1.9458e-02, 1.2852e-02, -2.7663e-03, -3.0382e-03, 2.8648e-03, -1.1371e-03, 2.0807e-04, -7.8756e-06, -1.6336e-06),
    4: (2.3539, -3.8379e-02, 3.1581e-02, -9.1462e-03, -3.7555e-03, 5.7034e-03, -2.8869e-03, 7.9006e-04, -1.0631e-04, 5.3409e-06),
    5: (-0.33554, -1.7891e-02, 1.8435e-02, 7.4253e-03, -2.7403e-02, 3.1874e-02, -2.1749e-02, 9.2277e-03, -2.2486e-03, 2.4552e-04),
    6: (30.0, -2.7255e-02, -2.0888e-02, 1.4218e-02, 8.6725e-03, -3.6884e-02, 3.7264e-02, -1.8954e-02, 4.9634e-03, -5.2554e-04),
    7: (30.0, 3.1179e-02, -1.2203e-01, 1.4163e-01, -1.0812e-01, 5.4706e-02, -1.8607e-02, 4.1348e-03, -5.3301e-04, 2.9859e-05),
    8: (-30.0, 7.4125e-02, -1.6763e-01, 1.634e-01, -9.647e-02, 3.6841e-02, -8.9493e-03, 1.3188e-03, -1.0589e-04, 3.4486e-06),
    9: (7.5471, 5.3533e-02, -1.1172e-01, 9.4006e-02, -5.6223e-02, 2.4081e-02, -6.8645e-03, 1.2138e-03, -1.1899e-04, 4.8914e-06),
    10: (9.5131, 3.3448e-02, -4.0937e-02, 2.6454e-02, -1.2626e-02, 3.931e-03, -7.6488e-04, 8.9981e-05, -5.876e-06, 1.6375e-07),
    11: (8.6951, -6.399e-02, 2.2736e-02, -4.5419e-04, -3.5081e-03, 1.454e-03, -2.7704e-04, 2.8383e-05, -1.5176e-06, 3.3291e-08),
    12: (-3.123, -7.9506e-03, -6.5874e-03, -1.0379e-04, 1.4719e-04, -3.8737e-05, 1.5835e-05, -2.771e-06, 2.035e-07, -5.3983e-09),
    13: (29.234, 7.143e-02, -3.5574e-02, 7.3111e-03, -8.1185e-04, 4.254e-05, 9.9959e-07, -3.2487e-07, 2.0592e-08, -4.6002e-10),
    14: (-10.673, -6.1119e-02, 1.7888e-02, -2.3088e-03, 1.5246e-04, -3.586e-06, -1.7452e-07, 1.4934e-08, -3.9332e-10, 3.4015e-12),
    15: (-6.8682, -4.0606e-02, 1.2496e-02, -2.7764e-03, 4.2232e-04, -4.3605e-05, 3.0098e-06, -1.3211e-07, 3.3111e-09, -3.5886e-11),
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
