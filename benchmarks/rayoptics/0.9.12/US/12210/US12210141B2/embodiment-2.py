"""US12210141B2/embodiment-2: wide-angle lens, 7 elements, 4.715 mm, f/2.199. RayOptics 0.9.12.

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
EPD = 4.715 / 2.199
HALF_FIELD = 48.087

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.278, None),  # 1: stop
    (1.878, 0.52, (1.535, 55.685)),
    (4.806, 0.136, None),
    (9.367, 0.25, (1.671, 19.239)),
    (6.159, 0.232, None),  # 5
    (42.99, 0.464, (1.535, 55.685)),
    (-8.46, 0.159, None),
    (90.485, 0.309, (1.671, 19.239)),
    (9.281, 0.434, None),
    (-4.431, 0.445, (1.567, 37.4)),  # 10
    (-4.471, 0.062, None),
    (2.672, 0.525, (1.535, 55.685)),
    (8.161, 0.549, None),
    (3.178, 0.54, (1.535, 55.685)),
    (1.323, 0.419, None),  # 15
    (0.0, 0.21, (1.517, 64.166)),
    (0.0, 0.526, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-0.8343, 1.428e-02, 2.143e-02, -1.081e-01, 3.399e-01, -6.808e-01, 8.446e-01, -6.365e-01, 2.635e-01, -4.619e-02),
    3: (16.17, -5.999e-02, 3.23e-03, -1.738e-01, 7.423e-01, -1.866e+00, 2.823e+00, -2.554e+00, 1.267e+00, -2.657e-01),
    4: (54.96, -7.304e-02, 4.083e-02, -1.677e-01, 7.543e-01, -1.773e+00, 2.544e+00, -2.227e+00, 1.09e+00, -2.271e-01),
    5: (25.81, -3.931e-02, 1.572e-02, 2.229e-02, -9.246e-04, -5.808e-03, -1.642e-02, 1.28e-02, 0.0, 0.0),
    6: (-64.1, 4.844e-04, -6.121e-02, 2.277e-01, -9.097e-01, 2.187e+00, -3.312e+00, 3.048e+00, -1.57e+00, 3.476e-01),
    7: (41.05, -3.413e-03, -3.761e-02, 9.501e-02, -2.719e-01, 4.609e-01, -5.102e-01, 3.468e-01, -1.321e-01, 2.229e-02),
    8: (-98.0, -9.561e-02, -1.372e-02, 6.69e-02, -1.914e-01, 3.487e-01, -3.783e-01, 2.327e-01, -7.282e-02, 8.825e-03),
    9: (-76.18, -6.592e-02, 1.391e-02, -2.537e-02, 1.374e-02, 1.957e-02, -3.317e-02, 2.059e-02, -5.861e-03, 6.321e-04),
    10: (2.123, 1.914e-02, 1.925e-02, -2.225e-02, -2.301e-02, 3.992e-02, -2.431e-02, 7.561e-03, -1.182e-03, 7.32e-05),
    11: (1.082, -1.271e-01, 1.489e-01, -1.263e-01, 7.041e-02, -2.681e-02, 7.434e-03, -1.44e-03, 1.67e-04, -8.46e-06),
    12: (-16.26, 1.863e-02, -1.72e-02, -1.483e-02, 1.31e-02, -4.617e-03, 8.77e-04, -8.991e-05, 4.427e-06, -7.088e-08),
    13: (-3.956, 7.202e-02, -6.225e-02, 1.86e-02, -2.324e-03, -2.513e-04, 1.333e-04, -1.919e-05, 1.25e-06, -3.122e-08),
    14: (-26.17, -1.638e-01, 7.232e-02, -2.396e-02, 5.546e-03, -8.263e-04, 7.751e-05, -4.438e-06, 1.42e-07, -1.949e-09),
    15: (-5.719, -8.485e-02, 3.461e-02, -1.025e-02, 1.971e-03, -2.386e-04, 1.798e-05, -8.177e-07, 2.063e-08, -2.23e-10),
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
