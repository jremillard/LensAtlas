"""US10416414B2/embodiment-3: miniature camera lens, 7 elements, 3.909 mm, f/2.15. RayOptics
0.9.12.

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
EPD = 3.909 / 2.15
HALF_FIELD = 37.345

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.1, None),  # 1: stop
    (1.425, 0.22, (1.6613, 20.37)),
    (1.153, 0.055, None),
    (1.512, 0.651, (1.5352, 56.09)),
    (50.351, 0.475, None),  # 5
    (43.935, 0.22, (1.6355, 23.97)),
    (6.109, 0.146, None),
    (-14.716, 0.471, (1.6447, 22.48)),
    (-7.94, 0.288, None),
    (-2.018, 0.456, (1.5352, 56.09)),  # 10
    (-0.946, 0.03, None),
    (10.249, 0.481, (1.755, 51.16)),
    (3.115, 0.06, None),
    (2.512, 0.44, (1.9229, 20.88)),
    (1.381, 0.465, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -8.3489e-02, -3.1408e-02, -4.94e-03, -1.7681e-02, 4.9213e-02, -6.3141e-02, 2.2953e-02),
    3: (0.0, -1.0398e-01, -1.1181e-01, 3.5957e-02, -1.789e-02, -9.1097e-02, 5.6932e-02, -9.45e-03),
    4: (0.11354, 2.7447e-03, -6.3252e-02, 6.6864e-02, -5.5278e-02, -7.3628e-02, 1.1245e-01, -4.2927e-02),
    5: (0.0, -4.9764e-02, 5.699e-02, -1.555e-01, 1.2686e-01, 2.8961e-02, -8.8877e-02, 2.4899e-02),
    6: (0.0, -1.3e-01, -6.4103e-02, 1.9001e-02, -2.2204e-02, 2.8867e-03, 8.3336e-04, 2.19e-04),
    7: (0.0, -7.2717e-02, -1.9232e-02, 1.9167e-02, -9.8577e-04, -4.2894e-03, -1.8319e-03, 5.628e-03),
    8: (0.0, -4.1336e-02, 4.3798e-02, 1.4102e-03, -1.8941e-02, 2.4732e-03, 2.398e-03, 8.5997e-04),
    9: (0.0, -6.2242e-02, 3.2651e-02, -1.529e-02, 8.2282e-03, -6.2193e-04, -1.5979e-03, 8.2708e-04),
    10: (0.49432, 1.4329e-02, 2.3688e-02, -2.5685e-03, -2.3212e-03, -6.8221e-04, 1.2467e-03, -2.3309e-05),
    11: (-2.8811, -4.1922e-02, 3.7583e-02, -4.6933e-03, 5.4608e-05, -7.9732e-05, -3.5808e-05, -2.6507e-06),
    12: (0.0, -8.3852e-03, -1.132e-03, 1.885e-05, 3.6617e-05, -4.5773e-06, -7.711e-07, 2.9184e-08),
    13: (-12.748, -7.2607e-03, -1.7205e-03, -1.5913e-04, -2.8339e-05, 1.3161e-05, 2.7307e-07, -2.262e-07),
    14: (-6.0672, -3.8522e-02, 3.7119e-03, -1.1278e-04, 3.1821e-05, 3.2405e-08, -8.0467e-07, 3.1969e-08),
    15: (-7.6466, -3.0977e-02, 4.0792e-03, -1.1453e-04, -1.2531e-05, 6.6609e-07, 6.5851e-08, -1.2595e-08),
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
