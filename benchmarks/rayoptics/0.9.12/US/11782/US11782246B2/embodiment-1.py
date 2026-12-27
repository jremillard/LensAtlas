"""US11782246B2/embodiment-1: wide-angle lens, 5 elements, 1.758 mm, f/2.31. RayOptics 0.9.12.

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
EPD = 1.758 / 2.31
HALF_FIELD = 55.9

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.643, None),  # 1: stop
    (12.191, 0.26, (1.5444, 55.82)),
    (2.278, 0.398, None),
    (4.503, 0.494, (1.5444, 55.82)),
    (-1.644, 0.229, None),  # 5
    (2.745, 0.203, (1.67, 19.39)),
    (2.192, 0.178, None),
    (-2.625, 0.709, (1.5444, 55.82)),
    (-0.636, 0.047, None),
    (2.041, 0.493, (1.67, 19.39)),  # 10
    (0.658, 0.499, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.271, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-95.354, 6.3937e-01, -1.3484e+00, 6.8717e+00, -3.0421e+01, 8.7664e+01, -1.5466e+02, 1.6147e+02, -9.194e+01, 2.1967e+01),
    3: (10.168, 1.1689e+00, -6.781e+00, 7.1708e+01, -4.0387e+02, 8.0584e+02, 2.6775e+03, -1.7855e+04, 3.5717e+04, -2.5618e+04),
    4: (-9.8643, 4.93e-01, -2.9779e+01, 8.1483e+02, -1.3446e+04, 1.3805e+05, -8.9592e+05, 3.5835e+06, -8.092e+06, 7.9123e+06),
    5: (-0.96775, -5.1095e-01, -1.2642e+00, 5.1412e+01, -7.4878e+02, 5.702e+03, -2.5516e+04, 6.7135e+04, -9.6299e+04, 5.7987e+04),
    6: (4.1093, -4.3103e-01, -5.6752e-01, -7.079e+00, 9.4055e+01, -4.6003e+02, 1.1925e+03, -1.7333e+03, 1.3184e+03, -4.0154e+02),
    7: (-9.1867, 2.1047e-01, -2.8254e+00, 9.6101e+00, -1.3478e+01, -4.3034e+00, 4.2712e+01, -6.1814e+01, 3.9621e+01, -9.8614e+00),
    8: (-43.544, 2.4549e-01, -2.319e-01, -3.0298e+00, 1.2896e+01, -1.9244e+01, 7.1129e+00, 1.1599e+01, -1.3431e+01, 4.1635e+00),
    9: (-0.94902, 6.8079e-01, -9.4474e-02, -5.7266e+00, 2.0776e+01, -3.772e+01, 3.998e+01, -2.4193e+01, 7.4674e+00, -8.5878e-01),
    10: (-72.192, 3.7437e-01, -1.5458e+00, 1.9655e+00, -5.6871e-01, -1.4397e+00, 1.9418e+00, -1.0779e+00, 2.8969e-01, -3.0808e-02),
    11: (-6.1137, 2.2724e-02, -4.4406e-01, 7.6607e-01, -7.1478e-01, 4.1012e-01, -1.4913e-01, 3.3625e-02, -4.3013e-03, 2.3891e-04),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
