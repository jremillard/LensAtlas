"""US12197040B2/embodiment-7: miniature camera lens, 8 elements, 6.88 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 6.88 / 1.78
HALF_FIELD = 39.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.799, None),  # 1: stop
    (2.6138, 1.11, (1.545, 56.1)),
    (15.099, 0.123, None),
    (12.0872, 0.337, (1.686, 18.4)),
    (5.0107, 0.455, None),  # 5
    (14.3383, 0.35, (1.66, 20.4)),
    (18.1961, 0.302, None),
    (-31.2113, 0.697, (1.548, 45.8)),
    (-11.5327, 0.684, None),
    (7.2295, 0.46, (1.566, 37.4)),  # 10
    (18.5026, 0.54, None),
    (-5.2958, 0.52, (1.566, 37.4)),
    (-4.2286, -0.942, None),
    (0.0, 1.031, None),
    (7.3332, 0.56, (1.544, 56)),  # 15
    (1.8034, 0.15, None),
    (2.3426, 0.563, (1.544, 56)),
    (2.7891, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.402, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.801779, 5.97328e-03, 5.55658e-04, 3.7968e-05, 6.30048e-05, -5.21733e-05, 1.74482e-05, -2.49784e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-77.8897, -9.07659e-03, 7.39656e-03, -3.14287e-03, 7.93435e-04, -1.21494e-04, 7.79e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (23.6768, -1.88988e-02, 1.45018e-02, -5.82191e-03, 1.48706e-03, -1.65215e-04, -4.00071e-06, 3.17741e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.76106, -1.09103e-02, 8.22941e-03, -9.22639e-04, -2.29936e-03, 1.9355e-03, -6.50142e-04, 8.94033e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (63.2233, -2.32259e-02, -1.77432e-03, -3.02238e-03, 2.71784e-03, -1.65572e-03, 5.94092e-04, -7.87008e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (89.4038, -2.04789e-02, -1.41792e-03, -2.754e-03, 2.16506e-03, -8.73603e-04, 2.43586e-04, -7.13127e-06, -4.58177e-06, 0.0, 0.0, 0.0, 0.0),
    8: (84.5673, -1.33757e-02, 3.07492e-03, -7.79059e-03, 8.91175e-03, -6.91643e-03, 3.38457e-03, -9.62605e-04, 1.47745e-04, -9.52198e-06, 0.0, 0.0, 0.0),
    9: (25.9446, -1.74825e-02, 6.89255e-03, -8.91187e-03, 6.9962e-03, -3.41452e-03, 1.00293e-03, -1.64575e-04, 1.24178e-05, -1.77096e-07, 0.0, 0.0, 0.0),
    10: (-6.01018, -2.77225e-03, -7.29707e-03, 2.14718e-04, 9.13785e-04, -6.38994e-04, 2.02875e-04, -3.72501e-05, 3.83423e-06, -1.639e-07, 0.0, 0.0, 0.0),
    11: (-1.0, 1.99186e-02, -2.00648e-02, 5.72805e-03, -1.06055e-03, 9.6391e-05, -1.11142e-05, 5.24258e-06, -1.06476e-06, 8.93164e-08, -2.72205e-09, 0.0, 0.0),
    12: (-99.0, 3.41402e-02, -2.86206e-02, 4.75783e-03, 1.38935e-03, -8.96949e-04, 2.29238e-04, -3.47862e-05, 3.21167e-06, -1.64956e-07, 3.58945e-09, 0.0, 0.0),
    13: (-98.7651, 4.61207e-02, -4.17765e-02, 1.51271e-02, -3.29067e-03, 5.03106e-04, -5.92322e-05, 5.32379e-06, -3.30613e-07, 1.21289e-08, -1.93979e-10, 0.0, 0.0),
    15: (-25.4825, -4.92878e-02, 1.87081e-02, -7.67789e-03, 2.13797e-03, -3.85391e-04, 4.71045e-05, -3.97943e-06, 2.29076e-07, -8.55688e-09, 1.86497e-10, -1.79719e-12, 0.0),
    16: (-20.5955, -4.87261e-02, 3.73774e-02, -1.48603e-02, 3.62248e-03, -5.79964e-04, 6.19107e-05, -4.39576e-06, 2.0358e-07, -5.86444e-09, 9.45684e-11, -6.44785e-13, 0.0),
    17: (-24.1414, -3.992e-02, 2.02829e-02, -5.84031e-03, 1.14711e-03, -1.59863e-04, 1.55986e-05, -1.05832e-06, 4.97043e-08, -1.59008e-09, 3.31951e-11, -4.09156e-13, 2.26451e-15),
    18: (-0.816248, -5.44941e-02, 1.27522e-02, -2.76567e-03, 4.61707e-04, -5.33954e-05, 4.14669e-06, -2.16068e-07, 7.54278e-09, -1.7361e-10, 2.52608e-12, -2.11391e-14, 7.859e-17),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 15, 8: 17}  # number: front surface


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
