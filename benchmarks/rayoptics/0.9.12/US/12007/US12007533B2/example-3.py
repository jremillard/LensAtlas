"""US12007533B2/example-3: miniature camera lens, 7 elements, 4.26 mm, f/1.49. RayOptics 0.9.12.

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
EPD = 4.26 / 1.49
HALF_FIELD = 43.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.62, None),  # 1: stop
    (1.9277, 0.7886, (1.56, 58.4)),
    (4.9703, 0.0579, None),
    (8.4599, 0.23, (1.67, 20.4)),
    (5.1708, 0.1573, None),  # 5
    (5.0132, 0.23, (1.62, 23.5)),
    (4.5678, 0.2344, None),
    (55.0824, 0.5711, (1.55, 56.1)),
    (-7.3033, 0.5292, None),
    (3.349, 0.2645, (1.67, 20.4)),  # 10
    (2.921, 0.2221, None),
    (8.5867, 0.4915, (1.55, 56.1)),
    (-3.7141, 0.7047, None),
    (-3.6741, 0.23, (1.54, 55.9)),
    (2.4675, 0.168, None),  # 15
    (0.0, 0.21, (1.52, 64.2)),
    (0.0, 0.2407, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (0.2398, -7.4461e-03, 1.2968e-02, -3.2655e-02, 3.7772e-02, -2.2688e-02, 3.6441e-03, 2.9944e-03, -1.6841e-03, 2.4941e-04),
    3: (-1.0, -1.4289e-02, -5.378e-02, -4.804e-02, 2.4182e-01, -2.924e-01, 1.8205e-01, -6.4877e-02, 1.2817e-02, -1.1237e-03),
    4: (-2.9789, 1.2517e-02, -9.3567e-02, 7.8983e-02, 2.3148e-02, -2.2577e-02, -4.8757e-02, 5.8787e-02, -2.3424e-02, 3.2728e-03),
    5: (1.9285, 2.6331e-02, -1.432e-03, -1.9087e-01, 8.0723e-01, -1.5859e+00, 1.7918e+00, -1.1968e+00, 4.3658e-01, -6.6369e-02),
    6: (-19.1186, -3.2635e-02, 2.6911e-02, -1.7368e-01, 4.7315e-01, -7.8624e-01, 8.3218e-01, -5.4897e-01, 2.056e-01, -3.2747e-02),
    7: (7.3677, -6.0016e-02, 3.8345e-02, -1.413e-01, 3.5882e-01, -6.2117e-01, 7.1611e-01, -5.1461e-01, 2.0826e-01, -3.5619e-02),
    8: (16.9854, -4.3348e-02, 3.8783e-02, -1.9439e-01, 4.6209e-01, -7.4216e-01, 7.5935e-01, -4.7671e-01, 1.6508e-01, -2.3841e-02),
    9: (1.838, -4.291e-02, -8.4758e-03, 1.1342e-02, -1.8478e-02, 4.7297e-03, 7.8346e-03, -7.7487e-03, 2.7298e-03, -3.4986e-04),
    10: (-2.6861, -4.0233e-02, -8.5901e-02, 1.3813e-01, -9.8611e-02, 3.4059e-02, -3.9811e-03, -9.0682e-04, 3.2479e-04, -2.7775e-05),
    11: (-23.1348, 1.123e-01, -2.9441e-01, 3.0742e-01, -1.8662e-01, 6.8834e-02, -1.5494e-02, 2.046e-03, -1.418e-04, 3.7858e-06),
    12: (-0.9261, 1.1629e-01, -1.6003e-01, 9.4473e-02, -3.5296e-02, 9.2539e-03, -1.9341e-03, 3.1151e-04, -3.0822e-05, 1.2991e-06),
    13: (-0.2261, 1.1788e-01, -5.2915e-02, -3.4792e-03, 1.4349e-02, -6.8009e-03, 1.5878e-03, -2.0321e-04, 1.3639e-05, -3.763e-07),
    14: (-0.1573, -8.8923e-02, 4.3355e-02, -1.414e-02, 4.5955e-03, -1.1045e-03, 1.6526e-04, -1.4552e-05, 6.9386e-07, -1.3874e-08),
    15: (-0.5379, -1.6779e-01, 9.311e-02, -3.9798e-02, 1.1749e-02, -2.3276e-03, 2.9898e-04, -2.3686e-05, 1.0463e-06, -1.9655e-08),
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
