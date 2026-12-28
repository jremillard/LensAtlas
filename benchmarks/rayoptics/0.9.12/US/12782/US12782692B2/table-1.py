"""US12782692B2/table-1: wide-angle lens, 6 elements, 2.466 mm, f/2.26. RayOptics 0.9.12.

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
EPD = 2.466 / 2.26
HALF_FIELD = 72.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -3.196, None),  # 1: stop
    (14.829, 0.642, (1.5362, 55.62)),
    (1.783, 0.82, None),
    (14.415, 0.395, (1.6613, 20.37)),
    (8.903, 1.441, None),  # 5
    (194.524, 1.662, (1.7292, 54.67)),
    (-2.889, 0.933, None),
    (6.527, 2.2, (1.5362, 55.62)),
    (-2.653, 0.005, None),
    (-2.653, 1.002, (1.6613, 20.37)),  # 10
    (10.535, 0.778, None),
    (1.959, 0.926, (1.5362, 55.62)),
    (5.123, 0.486, None),
    (0.0, 0.3, (1.5168, 64.17)),
    (0.0, 0.05, None),  # 15
    (0.0, 0.4, (1.5168, 64.17)),
    (0.0, 0.585, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    2: (12.4203, 4.9853e-02, -3.1839e-02, 9.9544e-03, -1.8999e-03, 2.3537e-04, -1.9053e-05, 9.7373e-07, -2.8523e-08, 3.649e-10, 0.0, 0.0, 0.0, 0.0, 0.0),
    3: (-0.377251, 8.438e-02, -1.5425e-02, -8.6952e-02, 1.0499e-01, -7.1357e-02, 3.2277e-02, -9.1674e-03, 1.4306e-03, -9.2369e-05, 0.0, 0.0, 0.0, 0.0, 0.0),
    4: (-29.7229, 6.622e-02, -1.0794e-02, -4.7806e-02, 8.9074e-02, -8.8325e-02, 5.8248e-02, -2.5646e-02, 7.0099e-03, -1.0577e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    5: (7.66465, 6.6218e-02, 1.1797e-02, -7.4114e-02, 1.4339e-01, -1.4899e-01, 1.0177e-01, -4.6741e-02, 1.2649e-02, -1.461e-03, 0.0, 0.0, 0.0, 0.0, 0.0),
    8: (-31.381, 1.4269e-02, -3.4707e-03, 1.1969e-04, 1.0316e-03, -8.4751e-04, 3.4573e-04, -7.9461e-05, 9.8233e-06, -5.1126e-07, 0.0, 0.0, 0.0, 0.0, 0.0),
    9: (-3.25037, -1.0104e-01, 4.8261e-02, 4.4816e-03, -2.0685e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4509e-05, 2.1324e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    10: (-3.25037, -1.0104e-01, 4.8261e-02, 4.4816e-03, -2.0685e-02, 1.2146e-02, -3.5902e-03, 5.9962e-04, -5.4509e-05, 2.1324e-06, 0.0, 0.0, 0.0, 0.0, 0.0),
    11: (-80.9912, -5.7687e-02, 3.4163e-02, -1.3455e-02, 3.8863e-03, -8.6115e-04, 1.4594e-04, -1.7226e-05, 1.2135e-06, -3.7659e-08, 0.0, 0.0, 0.0, 0.0, 0.0),
    12: (-8.23885, 4.9508e-02, -6.6536e-02, 4.2162e-02, -1.7554e-02, 4.7179e-03, -7.2317e-04, 2.3412e-05, 1.3512e-05, -2.6861e-06, 1.9333e-07, 1.7877e-09, -1.2226e-09, 7.6317e-11, -1.6104e-12),
    13: (-5.13229, 1.4933e-03, -4.779e-03, -4.9286e-03, 8.3462e-03, -5.6241e-03, 2.3082e-03, -6.4172e-04, 1.2579e-04, -1.7614e-05, 1.7537e-06, -1.2135e-07, 5.5478e-09, -1.5068e-10, 1.8404e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
