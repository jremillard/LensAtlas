"""US12554099B2/embodiment-7: miniature camera lens, 11 elements, 7.43 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 7.43 / 1.8
HALF_FIELD = 39.1

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (3.445, 1.22, (1.545, 56.1)),  # 1
    (33.333, 0.088, None),
    (0.0, 0.0, None),  # 3: stop
    (7.296, 0.233, (1.679, 18.4)),
    (4.637, 0.516, None),  # 5
    (13.977, 0.28, (1.686, 18.4)),
    (9.482, 0.168, None),
    (15.281, 0.443, (1.544, 56)),
    (-71.128, 0.063, None),
    (-22.907, 0.437, (1.559, 40.4)),  # 10
    (-19.345, 0.093, None),
    (-22.685, 0.38, (1.587, 28.3)),
    (-67.107, 0.096, None),
    (-21.45, 0.584, (1.544, 56)),
    (-14.672, 0.201, None),  # 15
    (-5515.024, 0.43, (1.587, 28.3)),
    (15.487, 0.052, None),
    (4.519, 0.588, (1.562, 44.6)),
    (6.745, 0.414, None),
    (2.854, 0.606, (1.544, 56)),  # 20
    (3.995, 0.98, None),
    (-11.537, 0.72, (1.534, 56)),
    (5.761, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.279, None),  # 25
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    1: (-0.61429, 2.4929e-03, -3.2298e-04, 2.6663e-04, -8.6921e-05, 1.4514e-05, -1.116e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (-27.342, 1.8974e-02, -1.7286e-02, 8.387e-03, -2.312e-03, 3.3823e-04, -2.0531e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-2.8806, 2.7154e-02, -2.963e-02, 1.5025e-02, -4.1464e-03, 6.0502e-04, -3.5269e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-0.76508, 1.2275e-02, -1.7578e-02, 8.5622e-03, -2.2221e-03, 2.8831e-04, -1.4396e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-78.077, -7.9517e-03, -7.9377e-03, 2.6728e-03, 5.5795e-05, -1.3522e-04, 1.427e-05, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (3.5886, -5.0998e-03, -1.4113e-02, 5.4699e-03, 2.9611e-05, -3.7229e-04, 8.103e-05, -5.6326e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-95.712, 1.0213e-02, -1.0178e-02, -1.5952e-04, 2.5449e-03, -1.104e-03, 1.9433e-04, -1.2431e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (48.867, 2.3158e-02, -3.1723e-02, 1.5868e-02, -3.2765e-03, 5.7018e-05, 6.7079e-05, -6.4545e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-42.964, 2.7274e-02, -3.7408e-02, 2.0932e-02, -5.7938e-03, 7.7992e-04, -3.9148e-05, -2.8876e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (0.0, 1.8369e-02, -2.2643e-02, 1.0713e-02, -2.934e-03, 4.4967e-04, -3.432e-05, 9.9551e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, 7.4454e-03, -1.1894e-02, 3.042e-03, 7.4283e-04, -5.9947e-04, 1.3991e-04, -1.468e-05, 5.8952e-07, 0.0, 0.0, 0.0, 0.0),
    13: (26.526, 4.2365e-03, -8.0909e-03, 4.574e-03, -1.2798e-03, 1.8451e-04, -1.3051e-05, 3.4952e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (14.879, 2.6601e-03, -5.1484e-03, 2.9265e-03, -8.4306e-04, 1.281e-04, -9.7546e-06, 2.9258e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (0.0, -1.1787e-02, 6.1298e-03, -5.6967e-03, 2.4004e-03, -5.4437e-04, 7.2071e-05, -5.4066e-06, 1.875e-07, -8.4541e-10, 0.0, 0.0, 0.0),
    16: (0.0, -1.0026e-02, 9.6923e-03, -7.8819e-03, 2.6299e-03, -4.5166e-04, 3.8332e-05, -1.2262e-06, -3.0558e-09, 0.0, 0.0, 0.0, 0.0),
    17: (0.0, 4.4339e-03, -1.6773e-02, 8.5948e-03, -3.0759e-03, 7.7013e-04, -1.2749e-04, 1.2932e-05, -7.1546e-07, 1.6409e-08, 0.0, 0.0, 0.0),
    18: (-2.1189, 1.9489e-02, -2.0684e-02, 9.9989e-03, -3.3963e-03, 7.9632e-04, -1.2715e-04, 1.3476e-05, -9.1042e-07, 3.5714e-08, -6.2049e-10, 0.0, 0.0),
    19: (0.0, -9.2325e-03, 6.2346e-03, -2.5314e-03, 4.5546e-04, -2.9523e-05, -3.2281e-06, 7.8129e-07, -6.2731e-08, 2.36e-09, -3.4935e-11, 0.0, 0.0),
    20: (-1.1365, -2.6219e-02, -3.8421e-03, 2.4942e-03, -5.5313e-04, 4.8481e-05, 1.0801e-06, -5.5049e-07, 4.3878e-08, -1.5245e-09, 2.0326e-11, 0.0, 0.0),
    21: (-1.199, 1.1213e-03, -1.4535e-02, 6.1036e-03, -1.4724e-03, 2.3149e-04, -2.4688e-05, 1.7977e-06, -8.776e-08, 2.7353e-09, -4.895e-11, 3.8049e-13, 0.0),
    22: (-6.5518, -9.97e-03, -4.911e-03, 1.96e-03, -2.6532e-04, 1.3248e-05, 5.0203e-07, -1.0604e-07, 6.3627e-09, -1.9832e-10, 3.2562e-12, -2.2356e-14, 0.0),
    23: (0.0, -1.228e-02, -2.8664e-03, 1.4065e-03, -2.9559e-04, 3.9094e-05, -3.5415e-06, 2.2502e-07, -9.9987e-09, 3.0355e-10, -5.9865e-12, 6.9009e-14, -3.525e-16),
}  # fmt: skip

ELEMENTS = {
    1: 1,
    2: 4,
    3: 6,
    4: 8,
    5: 10,
    6: 12,
    7: 14,
    8: 16,
    9: 18,
    10: 20,
    11: 22,
}  # number: front surface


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
