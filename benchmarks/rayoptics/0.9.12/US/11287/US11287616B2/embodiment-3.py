"""US11287616B2/embodiment-3: miniature camera lens, 7 elements, 5.408 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 5.408 / 1.6
HALF_FIELD = 39.82

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.739, None),  # 1: stop
    (2.314, 0.998, (1.5444, 55.82)),
    (7.272, 0.085, None),
    (5.83, 0.262, (1.67, 19.39)),
    (4.144, 0.661, None),  # 5
    (24.082, 0.32, (1.67, 19.39)),
    (9.677, 0.066, None),
    (33.006, 0.648, (1.5444, 55.82)),
    (-14.41, 0.43, None),
    (15.815, 0.388, (1.5661, 37.71)),  # 10
    (8.336, 0.163, None),
    (1.984, 0.466, (1.5444, 55.82)),
    (5.406, 0.83, None),
    (-20.266, 0.421, (1.5346, 55.69)),
    (2.534, 0.335, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.391, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.00017401, -2.7953e-04, 4.9393e-03, -7.9246e-03, 8.4857e-03, -5.6364e-03, 2.3501e-03, -5.9833e-04, 8.5185e-05, -5.5628e-06),
    3: (-30.0, -3.738e-02, 2.5066e-02, -1.7268e-03, -8.9122e-03, 6.8929e-03, -2.453e-03, 3.713e-04, 8.6915e-06, -6.4702e-06),
    4: (-15.361, -5.8194e-02, 3.6543e-02, 8.7771e-03, -2.583e-02, 1.7439e-02, -5.5664e-03, 6.036e-04, 1.1053e-04, -2.5642e-05),
    5: (-0.65423, -2.5273e-02, 2.0305e-02, 7.2764e-03, -8.6098e-03, -4.7874e-03, 1.099e-02, -6.4963e-03, 1.6808e-03, -1.4885e-04),
    6: (-21.86, -3.907e-02, -3.0286e-04, -1.3764e-02, 3.4302e-02, -5.3153e-02, 4.5589e-02, -2.2422e-02, 5.9189e-03, -6.423e-04),
    7: (-19.364, -1.5998e-02, -5.8941e-02, 8.1652e-02, -7.2719e-02, 4.1621e-02, -1.5905e-02, 4.0269e-03, -6.0045e-04, 3.938e-05),
    8: (30.0, 6.3183e-03, -7.7157e-02, 9.1394e-02, -6.3523e-02, 2.7771e-02, -7.3829e-03, 1.1391e-03, -9.1041e-05, 2.7054e-06),
    9: (30.0, -1.8831e-03, -3.7058e-02, 3.0288e-02, -1.7582e-02, 7.4745e-03, -1.9544e-03, 2.4986e-04, -4.845e-06, -1.2052e-06),
    10: (-7.199, 1.6178e-02, -1.5913e-02, 4.7725e-03, -5.3386e-04, -7.5637e-04, 4.6067e-04, -1.1344e-04, 1.3096e-05, -5.7864e-07),
    11: (7.8987, -1.0202e-01, 5.16e-02, -1.722e-02, 2.8416e-03, -1.877e-04, 2.0535e-05, -7.8692e-06, 1.095e-06, -4.921e-08),
    12: (-4.3245, -3.0363e-03, -1.6286e-02, 2.8759e-03, -1.2678e-03, 6.0342e-04, -1.3312e-04, 1.4937e-05, -8.4645e-07, 1.9336e-08),
    13: (-0.57685, 8.3049e-02, -6.1717e-02, 1.9363e-02, -3.6386e-03, 4.3366e-04, -3.2754e-05, 1.4815e-06, -3.4662e-08, 2.8206e-10),
    14: (4.9798, -1.0883e-01, 5.0106e-02, -1.1321e-02, 1.4957e-03, -1.2209e-04, 6.2276e-06, -1.9231e-07, 3.2588e-09, -2.2961e-11),
    15: (-11.54, -5.9303e-02, 2.2073e-02, -5.1871e-03, 7.2977e-04, -6.3185e-05, 3.4101e-06, -1.1155e-07, 2.0261e-09, -1.5897e-11),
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
