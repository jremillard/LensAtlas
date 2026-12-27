"""US12693497B2/table-1: miniature camera lens, 7 elements, 6.362 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 6.362 / 1.59
HALF_FIELD = 43.225

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.944, None),  # 1: stop
    (2.545, 1.015, (1.4959, 81.65)),
    (6.99, 0.378, None),
    (6.059, 0.265, (1.67, 19.39)),
    (5.243, 0.471, None),  # 5
    (78.376, 0.414, (1.5444, 55.82)),
    (-45.147, 0.188, None),
    (17.863, 0.29, (1.67, 19.39)),
    (9.774, 0.552, None),
    (38.84, 0.612, (1.5661, 37.71)),  # 10
    (7.479, 0.223, None),
    (2.219, 0.599, (1.5444, 55.82)),
    (14.765, 1.161, None),
    (-4.958, 0.433, (1.5346, 55.69)),
    (4.51, 0.45, None),  # 15
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.388, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.17673, 4.6453e-05, 4.2807e-03, -6.6577e-03, 6.6569e-03, -4.0998e-03, 1.5797e-03, -3.7137e-04, 4.8777e-05, -2.7602e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.82, 3.4442e-03, -9.0179e-04, -9.8534e-05, 3.2904e-04, -2.8807e-04, 1.3594e-04, -3.7131e-05, 5.5595e-06, -3.7163e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.991, -5.4055e-03, 1.1314e-03, -2.0564e-03, 3.7695e-03, -2.5073e-03, 9.8307e-04, -2.2201e-04, 2.6446e-05, -1.2194e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2245, -6.2339e-03, -2.6594e-04, 7.2235e-03, -1.1376e-02, 1.239e-02, -7.9967e-03, 3.0648e-03, -6.4372e-04, 5.7984e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.8656, -4.2229e-03, -1.0398e-02, 1.0406e-02, -1.0835e-02, 7.1277e-03, -3.0018e-03, 7.9008e-04, -1.175e-04, 7.6388e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.825, -1.2099e-02, 3.6189e-04, -8.4848e-03, 1.1819e-02, -1.0496e-02, 5.5943e-03, -1.7667e-03, 3.0848e-04, -2.3084e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (91.787, -5.4404e-02, 1.9682e-02, -3.1176e-02, 3.2474e-02, -2.2445e-02, 9.7897e-03, -2.6085e-03, 3.8998e-04, -2.5203e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-83.074, -3.662e-02, 1.4959e-02, -1.8444e-02, 1.4925e-02, -7.9553e-03, 2.7025e-03, -5.5886e-04, 6.3737e-05, -3.0309e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (98.204, -3.9748e-02, 2.8339e-02, -1.8412e-02, 8.7403e-03, -3.0016e-03, 6.9384e-04, -1.0138e-04, 8.3935e-06, -2.9675e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, -1.0863e-01, 4.9731e-02, -1.8749e-02, 5.7863e-03, -1.3512e-03, 2.1744e-04, -2.1949e-05, 1.2325e-06, -2.9235e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.7434, -3.1547e-03, -2.2579e-04, -1.8331e-03, 4.513e-04, -4.5695e-05, 2.3151e-06, -5.4125e-08, 2.3082e-10, 7.6681e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-87.215, 6.5598e-02, -2.5393e-02, 4.5896e-03, -4.8726e-04, 2.9652e-05, -7.9039e-07, -1.1815e-08, 1.2558e-09, -2.2076e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.67344, -4.7515e-02, 2.0965e-02, -4.6718e-03, 7.3098e-04, -9.015e-05, 9.1124e-06, -7.3938e-07, 4.6039e-08, -2.1036e-09, 6.7422e-11, -1.4264e-12, 1.7836e-14, -9.9705e-17, 0.0),
    15: (-33.458, -2.5643e-02, 5.536e-03, -3.8813e-04, -9.9655e-05, 2.6483e-05, -2.8691e-06, 1.7307e-07, -5.6755e-09, 4.6602e-11, 4.3535e-12, -2.1963e-13, 5.2229e-15, -6.834e-17, 3.9754e-19),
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
