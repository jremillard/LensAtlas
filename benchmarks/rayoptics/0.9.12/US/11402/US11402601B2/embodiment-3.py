"""US11402601B2/embodiment-3: miniature camera lens, 7 elements, 3.9 mm, f/1.85. RayOptics 0.9.12.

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
EPD = 3.9 / 1.85
HALF_FIELD = 44.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (1.87, 0.395, (1.545, 56.1)),  # 1
    (2.917, 0.157, None),
    (0.0, 0.364, None),  # 3: stop
    (8.31, 0.501, (1.544, 56)),
    (-4.111, 0.036, None),  # 5
    (-11.953, 0.23, (1.669, 19.5)),
    (9.527, 0.176, None),
    (-14.001, 0.259, (1.614, 26)),
    (17.107, 0.148, None),
    (-4.745, 0.715, (1.566, 37.4)),  # 10
    (-1.034, 0.05, None),
    (-33.778, 0.35, (1.669, 19.5)),
    (4.453, 0.323, None),
    (1.548, 0.38, (1.614, 26)),
    (0.888, 0.5, None),  # 15
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.695, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-0.63418, -7.6189e-03, 1.0132e-01, -1.803e-01, 1.4707e-01, -5.489e-02, 0.0, 0.0, 0.0, 0.0),
    2: (-3.4237, 2.5469e-02, -9.7951e-03, -3.1281e-02, -7.5113e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-50.668, -8.6188e-03, -1.3633e-01, 1.1528e-01, -1.4368e-01, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (-31.188, 7.223e-03, -8.7498e-01, 1.9295e+00, -1.8815e+00, 6.417e-01, 0.0, 0.0, 0.0, 0.0),
    6: (-23.409, 9.2689e-02, -1.2826e+00, 2.6985e+00, -2.3399e+00, 7.0633e-01, 0.0, 0.0, 0.0, 0.0),
    7: (-99.0, 5.7203e-02, -3.7118e-01, 2.7501e-01, 1.298e-02, -1.4344e-01, 5.3868e-02, 0.0, 0.0, 0.0),
    8: (76.259, -8.3072e-02, 3.9448e-01, -7.3201e-01, -3.4414e-01, 8.9906e-01, -3.1315e-01, 0.0, 0.0, 0.0),
    9: (99.0, -3.4448e-01, 1.0686e+00, -1.67e+00, 1.1691e+00, -3.6931e-01, 4.2129e-02, 0.0, 0.0, 0.0),
    10: (1.8113, -4.2034e-01, 1.167e+00, -1.6283e+00, 1.3193e+00, -6.1799e-01, 1.5286e-01, -1.5276e-02, 0.0, 0.0),
    11: (-1.5471, 1.5306e-01, -1.6892e-01, 1.3803e-01, -2.9879e-01, 3.9985e-01, -2.5576e-01, 8.2627e-02, -1.2945e-02, 7.7865e-04),
    12: (-81.988, 3.7926e-01, -3.4175e-01, 1.1931e-01, -2.7492e-02, 2.4759e-02, -2.0659e-02, 7.9848e-03, -1.4435e-03, 1.0015e-04),
    13: (-58.189, 2.247e-01, -8.8248e-02, -1.6631e-01, 2.0415e-01, -1.1091e-01, 3.4317e-02, -6.1572e-03, 5.9485e-04, -2.3936e-05),
    14: (-2.2259, -2.4979e-01, 4.2645e-02, 3.5805e-02, -2.8988e-02, 1.0798e-02, -2.3387e-03, 2.9595e-04, -2.0213e-05, 5.7473e-07),
    15: (-3.8165, -1.399e-01, 1.3821e-02, 2.5087e-02, -1.2661e-02, 2.8643e-03, -3.6337e-04, 2.6497e-05, -1.029e-06, 1.624e-08),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
