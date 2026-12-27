"""US11874441B2/embodiment-3: miniature camera lens, 9 elements, 8.562 mm, f/1.9. RayOptics 0.9.12.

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
EPD = 8.562 / 1.9
HALF_FIELD = 34.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.607, None),  # 1: stop
    (3.976, 0.885, (1.544, 55.9)),
    (6.942, 0.261, None),
    (7.309, 0.335, (1.639, 23.5)),
    (3.788, 0.067, None),  # 5
    (4.346, 1.304, (1.544, 55.9)),
    (76.04, 0.143, None),
    (39.887, 0.611, (1.544, 55.9)),
    (-27.261, 1.325, None),
    (-49.122, 1.316, (1.544, 55.9)),  # 10
    (-11.088, 0.203, None),
    (-8.664, 0.801, (1.639, 23.5)),
    (-14.797, 0.063, None),
    (52.856, 0.689, (1.544, 55.9)),
    (-17.76, 0.137, None),  # 15
    (-17.366, 0.454, (1.544, 55.9)),
    (-13.658, 0.579, None),
    (-25.77, 0.528, (1.535, 55.7)),
    (3.426, 0.6, None),
    (0.0, 0.21, (1.517, 64.2)),  # 20
    (0.0, 0.354, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.26032, 1.1846e-03, -3.1267e-04, 1.9605e-04, -1.4742e-04, 8.6533e-05, -3.0596e-05, 6.2571e-06, -6.7964e-07, 3.0518e-08),
    3: (-6.0061, 3.8133e-03, -1.0167e-03, 5.1705e-04, -3.3889e-04, 1.7501e-04, -5.6245e-05, 1.104e-05, -1.1819e-06, 5.2849e-08),
    4: (-16.537, -3.7083e-03, 2.826e-03, -3.384e-03, 2.3041e-03, -9.2276e-04, 2.2565e-04, -3.2858e-05, 2.6056e-06, -8.661e-08),
    5: (-9.6336, 7.3501e-03, -1.6447e-03, -9.0583e-04, 1.2868e-03, -6.2499e-04, 1.6874e-04, -2.6439e-05, 2.238e-06, -7.9469e-08),
    6: (-6.2175, 1.1536e-03, 7.8138e-04, -5.5997e-04, 1.4472e-04, 1.954e-05, -2.0777e-05, 5.0989e-06, -5.4793e-07, 2.2332e-08),
    7: (50.013, -1.6944e-02, 4.3435e-03, -3.226e-03, 1.7974e-03, -6.1388e-04, 1.3027e-04, -1.6633e-05, 1.1763e-06, -3.5078e-08),
    8: (-278.29, -2.1152e-02, 4.2401e-03, -2.7429e-03, 1.5315e-03, -4.9449e-04, 9.754e-05, -1.1483e-05, 7.4312e-07, -2.0609e-08),
    9: (-33.043, -1.0226e-02, 5.7437e-04, -6.4321e-05, -5.8062e-05, 5.2062e-05, -1.7011e-05, 2.7646e-06, -2.2745e-07, 7.586e-09),
    10: (315.68, -5.6606e-03, -5.0864e-04, -7.2545e-04, 4.1875e-04, -1.4348e-04, 3.0312e-05, -4.0218e-06, 3.0774e-07, -9.9949e-09),
    11: (-73.31, -8.068e-03, 3.051e-05, -1.0731e-03, 4.6046e-04, -8.8662e-05, 9.0881e-06, -5.1376e-07, 1.5864e-08, -2.2589e-10),
    12: (5.5728, -8.1676e-03, 3.0274e-03, -1.8399e-03, 6.2e-04, -1.1309e-04, 1.1918e-05, -7.4751e-07, 2.6776e-08, -4.8169e-10),
    13: (4.3579, -1.1146e-02, 2.8537e-03, -8.5234e-04, 1.4718e-04, -1.2971e-05, 5.3798e-07, -9.2656e-09, 1.6608e-10, -5.6479e-12),
    14: (108.28, 6.5332e-03, -3.5669e-03, 4.2493e-04, -9.7928e-05, 2.2103e-05, -2.7416e-06, 1.8783e-07, -6.8479e-09, 1.0479e-10),
    15: (-46.81, 2.2756e-02, -6.0068e-03, 7.0607e-04, -4.7603e-05, 1.9878e-06, -5.3181e-08, 9.5519e-10, -1.2377e-11, 9.4103e-14),
    16: (-24.23, 2.2598e-02, -6.0126e-03, 7.0622e-04, -4.7591e-05, 1.9883e-06, -5.3176e-08, 9.5496e-10, -1.239e-11, 9.4856e-14),
    17: (-96.14, 2.2913e-02, -6.0073e-03, 7.0609e-04, -4.7599e-05, 1.9878e-06, -5.3186e-08, 9.5506e-10, -1.2378e-11, 9.4722e-14),
    18: (3.2765, -1.2249e-02, 7.2429e-04, 8.422e-05, -1.4236e-05, 1.0064e-06, -4.4205e-08, 1.2629e-09, -2.1455e-11, 1.6215e-13),
    19: (-8.5669, -1.1078e-02, 1.282e-03, -8.9171e-05, 4.2578e-06, -1.6014e-07, 5.0353e-09, -1.192e-10, 1.7381e-12, -1.1202e-14),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14, 8: 16, 9: 18}  # number: front surface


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
