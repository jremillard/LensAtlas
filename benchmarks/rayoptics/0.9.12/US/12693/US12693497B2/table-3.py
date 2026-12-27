"""US12693497B2/table-3: miniature camera lens, 7 elements, 6.215 mm, f/1.59. RayOptics 0.9.12.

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
EPD = 6.215 / 1.59
HALF_FIELD = 43.89

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.877, None),  # 1: stop
    (2.549, 0.953, (1.4959, 81.65)),
    (7.303, 0.337, None),
    (6.298, 0.288, (1.67, 19.39)),
    (5.176, 0.492, None),  # 5
    (57.555, 0.482, (1.5444, 55.82)),
    (-45.154, 0.209, None),
    (17.91, 0.332, (1.67, 19.39)),
    (8.745, 0.491, None),
    (24.524, 0.681, (1.5661, 37.71)),  # 10
    (9.722, 0.259, None),
    (2.362, 0.582, (1.5444, 55.82)),
    (23.408, 1.183, None),
    (-4.626, 0.238, (1.5346, 55.69)),
    (4.354, 0.468, None),  # 15
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.418, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (-0.17673, 5.6361e-05, 4.2753e-03, -6.6415e-03, 6.6528e-03, -4.1017e-03, 1.5801e-03, -3.7141e-04, 4.8743e-05, -2.7749e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-18.82, 1.708e-03, -8.1327e-04, -1.4238e-04, 3.3188e-04, -2.8844e-04, 1.35e-04, -3.7089e-05, 5.6153e-06, -3.8316e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-17.991, -6.221e-03, 9.3033e-04, -1.9545e-03, 3.7722e-03, -2.5268e-03, 9.8857e-04, -2.2255e-04, 2.6115e-05, -1.1404e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-5.2245, -4.9585e-03, -5.6009e-05, 7.228e-03, -1.1321e-02, 1.2377e-02, -7.9992e-03, 3.0656e-03, -6.4354e-04, 5.7965e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (-3.8656, -3.2744e-03, -9.9163e-03, 1.0467e-02, -1.0813e-02, 7.1257e-03, -3.0023e-03, 7.8698e-04, -1.1727e-04, 7.8741e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (-5.825, -1.2632e-02, 4.7071e-04, -8.4817e-03, 1.1823e-02, -1.0509e-02, 5.5909e-03, -1.7662e-03, 3.0865e-04, -2.312e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (91.787, -5.6513e-02, 1.9904e-02, -3.1327e-02, 3.2439e-02, -2.2441e-02, 9.7901e-03, -2.6085e-03, 3.8996e-04, -2.5215e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-83.074, -3.7016e-02, 1.4721e-02, -1.8469e-02, 1.4923e-02, -7.9562e-03, 2.7023e-03, -5.5884e-04, 6.3717e-05, -3.0353e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (98.204, -4.1092e-02, 2.8041e-02, -1.8439e-02, 8.7405e-03, -3.0014e-03, 6.9385e-04, -1.0141e-04, 8.3897e-06, -2.9751e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-99.0, -1.0881e-01, 4.9717e-02, -1.8759e-02, 5.7868e-03, -1.3511e-03, 2.1744e-04, -2.1949e-05, 1.2325e-06, -2.925e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-5.7434, -3.1454e-03, -2.3276e-04, -1.8333e-03, 4.5131e-04, -4.5694e-05, 2.3151e-06, -5.4119e-08, 2.3075e-10, 7.6372e-12, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-87.215, 6.5389e-02, -2.5412e-02, 4.5889e-03, -4.8723e-04, 2.9652e-05, -7.9036e-07, -1.1811e-08, 1.2559e-09, -2.2078e-11, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-0.67344, -4.7584e-02, 2.0968e-02, -4.6716e-03, 7.3099e-04, -9.015e-05, 9.1124e-06, -7.3938e-07, 4.6039e-08, -2.1036e-09, 6.7422e-11, -1.4264e-12, 1.7836e-14, -9.9707e-17, 1.2077e-22),
    15: (-33.458, -2.5481e-02, 5.5266e-03, -3.88e-04, -9.9649e-05, 2.6483e-05, -2.8691e-06, 1.7307e-07, -5.6755e-09, 4.6602e-11, 4.3535e-12, -2.1963e-13, 5.2229e-15, -6.834e-17, 3.9751e-19),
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
