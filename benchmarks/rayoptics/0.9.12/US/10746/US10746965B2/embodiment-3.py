"""US10746965B2/embodiment-3: miniature camera lens, 6 elements, 3.5 mm, f/2.26. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 1  # not given in the patent
EPD = 3.5 / 2.26
HALF_FIELD = 40.15

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.213, None),  # 1: stop
    (1.263, 0.513, (1.54392, 55.9)),
    (8.513, 0.092, None),
    (-3.335, 0.2, (1.6612, 20.3)),
    (-237.479, 0.075, None),  # 5
    (1.544, 0.21, (1.615, 25.9)),
    (1.721, 0.409, None),
    (-2.826, 0.598, (1.54392, 55.9)),
    (-1.56, 0.562, None),
    (2.387, 0.332, (1.53463, 56.3)),  # 10
    (0.953, 0.189, None),
    (0.0, 0.27, (1.60176, 30.7)),
    (-12.777, 0.488, None),
]

ASPHERES = {  # surface: K, A3, A4, ... A12
    2: (0.0, 8.4746e-03, -2.033e-01, 1.5375e+00, -6.8302e+00, 1.7596e+01, -2.6739e+01, 2.2068e+01, -7.8312e+00, 0.0, 0.0),
    3: (0.0, 3.5044e-02, -4.6074e-01, 2.6398e+00, -1.0221e+01, 2.2842e+01, -3.0447e+01, 2.2174e+01, -6.8784e+00, 0.0, 0.0),
    4: (0.0, 3.391e-02, 1.7567e-02, 1.8396e+00, -6.6219e+00, 1.1918e+01, -1.1133e+01, 4.6901e+00, -4.0497e-01, 0.0, 0.0),
    5: (0.0, 2.2429e-02, -1.3663e-01, 1.942e+00, -6.6898e+00, 1.6219e+01, -2.4688e+01, 2.1894e+01, -8.3755e+00, 0.0, 0.0),
    6: (0.0, -2.2568e-02, -1.1062e-01, -2.0447e+00, 8.3766e+00, -1.7162e+01, 1.2748e+01, 2.3716e+01, -7.232e+01, 7.5204e+01, -2.9416e+01),
    7: (0.0, 1.8413e-02, -4.6749e-01, 1.5877e+00, -2.3535e+00, -8.8925e+00, 4.8041e+01, -9.9958e+01, 1.1114e+02, -6.4734e+01, 1.5458e+01),
    8: (0.0, -2.4234e-03, -1.1326e-01, 1.1596e+00, -7.3897e+00, 2.7121e+01, -6.0812e+01, 8.5241e+01, -7.3255e+01, 3.5675e+01, -7.6414e+00),
    9: (0.0, -4.7682e-02, 4.3834e-02, -2.9198e-01, 2.4792e+00, -9.708e+00, 2.1833e+01, -2.9438e+01, 2.3507e+01, -1.0156e+01, 1.814e+00),
    10: (0.0, 2.5679e-01, -2.5959e+00, 4.7993e+00, -5.1648e+00, 3.4632e+00, -1.3664e+00, 2.845e+01, -2.3766e-02, 0.0, 0.0),
    11: (-12.305, 7.0168e-02, -1.3035e-01, -7.5693e-01, 1.8017e+00, -1.8346e+00, 1.0069e+00, -2.9062e-01, 3.4568e-02, 0.0, 0.0),
    13: (-0.80158, 1.5472e-01, -9.4569e-02, -1.6742e-01, 3.3393e+00, -2.5174e-01, 9.7286e-02, -1.9037e-02, 1.4889e-03, 1.8854e-07, 8.2303e-08),
}  # fmt: skip

ELEMENTS = {6: 12}  # number: front surface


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
            sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
                r=radius,
                cc=conic,
                coefs=[0.0, 0.0, *terms],  # starts with r^1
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
