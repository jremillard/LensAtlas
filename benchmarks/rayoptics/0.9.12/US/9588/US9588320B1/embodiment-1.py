"""US9588320B1/embodiment-1: wide-angle lens, 6 elements, 4.075 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 4.075 / 1.4
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-40.99625704, 1.934, (1.515, 56.55)),  # 1
    (4.555209289, 5.923, None),
    (0.0, 0.495, None),  # 3: stop
    (5.333427366, 2.486, (1.544, 55.96)),
    (-6.781659971, 0.502, None),  # 5
    (-5.697794287, 0.38, (1.642, 22.46)),
    (-8.883957518, 0.401, None),
    (13.19225664, 1.236, (1.544, 55.96)),
    (21.55681832, 0.025, None),
    (8.987806345, 1.072, (1.515, 56.55)),  # 10
    (-3.158875374, 0.025, None),
    (-29.46491425, 1.031, (1.642, 22.46)),
    (3.593484273, 2.412, None),
    (0.0, 0.2, (1.517, 64.13)),
    (0.0, 1.42, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (43.10876, 7.054243e-03, -5.233264e-04, 3.07789e-05, -1.26065e-06, 3.319093e-08, -5.0516e-10, 3.38e-12),
    2: (-4.707622, 1.714312e-02, -1.502232e-04, -1.359611e-04, 2.680747e-05, -2.017491e-06, 6.604615e-08, -1.30163e-09),
    4: (2.616025, -8.377541e-03, -1.838068e-03, 1.233332e-03, -2.390895e-03, 1.998555e-03, -9.734019e-04, 2.478373e-04),
    5: (2.445397, -1.789549e-02, -3.65752e-03, -1.131622e-03, 1.390351e-03, -4.152857e-04, 5.487286e-05, -2.919339e-06),
    6: (5.645686, -3.379055e-03, -1.225453e-03, -5.979572e-03, 4.556449e-03, -1.177175e-03, 1.370522e-04, -5.974015e-06),
    7: (-21.17147, -1.370959e-02, 6.2502e-03, -5.854426e-03, 4.049451e-03, -1.314592e-03, 2.143097e-04, -1.399894e-05),
    8: (-5.28722, -2.937377e-02, 2.743532e-03, -2.457574e-03, 1.874319e-03, -6.013661e-04, 8.79248e-05, -4.770527e-06),
    9: (62.0, -1.359965e-01, 6.628518e-02, -2.129167e-02, 4.396344e-03, -5.542899e-04, 3.768879e-05, -1.052467e-06),
    10: (-21.14008, -1.263831e-01, 6.965399e-02, -2.116027e-02, 3.819371e-03, -4.042083e-04, 2.280473e-05, -5.165452e-07),
    11: (-7.699904, -1.927804e-02, 2.478376e-03, 1.438785e-03, -7.013749e-04, 1.253214e-04, -9.943196e-06, 2.898397e-07),
    12: (-61.55476, -2.492467e-02, -1.83536e-03, 3.201343e-03, -8.990757e-04, 1.245343e-04, -8.788363e-06, 2.494302e-07),
    13: (-0.3120467, -3.521844e-02, 5.629654e-03, -5.466925e-04, 2.231154e-05, 5.54899e-07, -9.39692e-08, 2.27836e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
