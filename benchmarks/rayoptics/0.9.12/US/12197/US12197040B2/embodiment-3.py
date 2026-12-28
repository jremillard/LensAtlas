"""US12197040B2/embodiment-3: miniature camera lens, 8 elements, 6.76 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 6.76 / 1.78
HALF_FIELD = 38.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.799, None),  # 1: stop
    (2.5999, 1.093, (1.545, 56.1)),
    (13.6912, 0.113, None),
    (11.2581, 0.32, (1.686, 18.4)),
    (4.9639, 0.468, None),  # 5
    (14.9675, 0.351, (1.66, 20.4)),
    (19.3416, 0.287, None),
    (-30.8577, 0.699, (1.544, 56)),
    (-13.051, -0.324, None),
    (0.0, 0.882, None),  # 10
    (6.3337, 0.46, (1.566, 37.4)),
    (12.4706, 0.648, None),
    (-7.7392, 0.52, (1.566, 37.4)),
    (-5.2112, 0.088, None),
    (7.8423, 0.56, (1.544, 56)),  # 15
    (1.9055, 0.151, None),
    (2.2732, 0.55, (1.544, 56)),
    (2.6948, 0.5, None),
    (0.0, 0.21, (1.517, 64.2)),
    (0.0, 0.427, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A26
    2: (-0.791058, 6.06617e-03, 5.64062e-04, 3.99231e-05, 6.42209e-05, -5.19079e-05, 1.74106e-05, -2.56662e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-61.516, -8.78065e-03, 7.40212e-03, -3.15456e-03, 7.91812e-04, -1.21655e-04, 8.02719e-06, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (23.1968, -1.89008e-02, 1.44492e-02, -5.8351e-03, 1.48301e-03, -1.6408e-04, -3.05676e-06, 3.24309e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (4.81958, -1.07656e-02, 8.00276e-03, -9.49354e-04, -2.28314e-03, 1.93004e-03, -6.55478e-04, 9.1314e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    6: (54.1579, -2.27757e-02, -2.14479e-03, -2.95259e-03, 2.71045e-03, -1.661e-03, 5.9704e-04, -7.63675e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (98.2099, -2.01152e-02, -1.56632e-03, -2.81753e-03, 2.17096e-03, -8.67683e-04, 2.45066e-04, -6.9549e-06, -4.55172e-06, 0.0, 0.0, 0.0, 0.0),
    8: (-20.7653, -1.25387e-02, 3.25602e-03, -7.76219e-03, 8.9037e-03, -6.91874e-03, 3.38427e-03, -9.62673e-04, 1.47727e-04, -9.51188e-06, 0.0, 0.0, 0.0),
    9: (33.8388, -1.9457e-02, 7.35093e-03, -8.93172e-03, 6.99508e-03, -3.41517e-03, 1.00262e-03, -1.64635e-04, 1.24213e-05, -1.70734e-07, 0.0, 0.0, 0.0),
    11: (-25.842, -2.15912e-03, 4.39385e-03, -1.34701e-02, 9.77796e-03, -4.22458e-03, 1.12348e-03, -1.80351e-04, 1.59308e-05, -5.86791e-07, 0.0, 0.0, 0.0),
    12: (-99.0, 5.10234e-03, 1.50339e-03, -8.71164e-03, 5.12384e-03, -1.65768e-03, 3.21062e-04, -3.61612e-05, 2.18037e-06, -5.49634e-08, 4.08203e-11, 0.0, 0.0),
    13: (-99.0, -2.78245e-03, -5.65706e-04, -4.59677e-03, 2.1986e-03, -4.01045e-04, 1.51585e-05, 5.49515e-06, -8.97542e-07, 5.46107e-08, -1.22459e-09, 0.0, 0.0),
    14: (-91.2908, -2.12336e-02, 1.26719e-02, -8.97277e-03, 3.4308e-03, -7.37297e-04, 9.38647e-05, -7.1277e-06, 3.08316e-07, -6.60976e-09, 4.59e-11, 0.0, 0.0),
    15: (-59.2915, -5.69598e-02, 2.44318e-02, -9.48436e-03, 2.3869e-03, -3.77611e-04, 3.90168e-05, -2.68353e-06, 1.21727e-07, -3.48444e-09, 5.66494e-11, -3.94544e-13, 0.0),
    16: (-15.8467, -2.62893e-02, 1.53869e-02, -5.1708e-03, 1.11666e-03, -1.66212e-04, 1.7005e-05, -1.17681e-06, 5.37242e-08, -1.54277e-09, 2.51726e-11, -1.77581e-13, 0.0),
    17: (-17.5899, -2.46541e-02, 4.01345e-03, 1.48379e-03, -7.57002e-04, 1.56362e-04, -1.93725e-05, 1.5707e-06, -8.526e-08, 3.0718e-09, -7.05081e-11, 9.33565e-13, -5.42822e-15),
    18: (-0.811859, -5.49748e-02, 1.10932e-02, -1.85652e-03, 2.31603e-04, -1.89887e-05, 8.83626e-07, -1.47433e-08, -5.28207e-10, 3.01093e-11, -4.52863e-13, -8.01582e-16, 5.48495e-17),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
