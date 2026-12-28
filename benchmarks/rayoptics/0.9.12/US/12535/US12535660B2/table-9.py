"""US12535660B2/table-9: wide-angle lens, 7 elements, 3.144 mm, f/1.9696. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 3.144 / 1.9696
HALF_FIELD = 60.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-4.4459, 0.6723, (1.5458, 56)),  # 1
    (18.0047, 0.09, None),
    (1.6717, 0.421, (1.5458, 56)),
    (2.2608, 0.403, None),
    (0.0, 0.0279, None),  # 5: stop
    (6.8028, 0.9638, (1.5458, 56)),
    (-2.2337, 0.348, None),
    (-6.8781, 0.33, (1.6769, 19.2)),
    (28.357, 0.2078, None),
    (-2.8371, 1.0667, (1.5458, 56)),  # 10
    (-1.0509, 0.03, None),
    (1.3886, 0.4, (1.5699, 37.4)),
    (0.8041, 0.6163, None),
    (11.7908, 0.48, (1.5458, 56)),
    (4.3228, 0.2723, None),  # 15
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A30
    1: (-32.271, 9.81e-02, -7.39e-02, 4.75e-02, -2.1e-02, 4.9e-03, 6e-04, -1e-03, 4e-04, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    2: (95.9661, 3.594e-01, -8.875e-01, 1.8045e+00, -3.0242e+00, 4.0221e+00, -4.1454e+00, 3.2604e+00, -1.9346e+00, 8.552e-01, -2.764e-01, 6.33e-02, -9.7e-03, 9e-04, 0.0),
    3: (-3.9537, 2.888e-01, -7.817e-01, 1.3801e+00, -1.8439e+00, 1.7379e+00, -1.1275e+00, 5.088e-01, -1.618e-01, 3.65e-02, -5.8e-03, 6e-04, 0.0, 0.0, 0.0),
    4: (3.8804, 2.7e-03, -1.281e-01, 1.699e-01, 1.346e-01, -1.3565e+00, 3.1484e+00, -4.0468e+00, 3.4001e+00, -1.9876e+00, 8.198e-01, -2.34e-01, 4.39e-02, -4.8e-03, 2e-04),
    6: (-32.3967, 1.17e-02, -3.27e-02, 6.39e-02, -1.108e-01, 9.21e-02, -4.42e-02, 1.36e-02, -2.9e-03, 4e-04, 0.0, 0.0, 0.0, 0.0, 0.0),
    7: (1.3824, -2.29e-02, -7.004e-01, 6.3405e+00, -3.64497e+01, 1.415207e+02, -3.855317e+02, 7.548784e+02, -1.0748365e+03, 1.1132604e+03, -8.290559e+02, 4.319334e+02, -1.492555e+02, 3.06956e+01, -2.8405e+00),
    8: (17.9694, -1.761e-01, 2.57e-02, -6.269e-01, 4.3662e+00, -1.61414e+01, 3.83417e+01, -6.20017e+01, 7.04037e+01, -5.68856e+01, 3.25822e+01, -1.29271e+01, 3.3755e+00, -5.211e-01, 3.6e-02),
    9: (-81.4061, -4.75e-02, -1.737e-01, 5.662e-01, -1.0432e+00, 1.2874e+00, -1.0922e+00, 6.522e-01, -2.785e-01, 8.54e-02, -1.87e-02, 2.8e-03, -3e-04, 0.0, 0.0),
    10: (-20.5997, 2.6e-02, -2.001e-01, 5.705e-01, -9.373e-01, 1.0131e+00, -7.714e-01, 4.302e-01, -1.788e-01, 5.54e-02, -1.26e-02, 2e-03, -2e-04, 0.0, 0.0),
    11: (-1.0381, 1.334e-01, -1.308e-01, 9e-04, 2.488e-01, -4.319e-01, 4.175e-01, -2.66e-01, 1.172e-01, -3.62e-02, 7.8e-03, -1.1e-03, 1e-04, 0.0, 0.0),
    12: (-2.0008, -1.933e-01, 1.142e-01, -4.83e-02, 1.36e-02, -2.6e-03, 3e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    13: (-3.2251, -9.17e-02, 5.77e-02, -2.78e-02, 9.7e-03, -2.5e-03, 5e-04, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    14: (-46.8038, -1.67e-02, 5.1e-03, -8e-04, 1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
    15: (-1.7401, -5.11e-02, 2.94e-02, -1.62e-02, 6.6e-03, -1.9e-03, 4e-04, -1e-04, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
# From surface 15, the last one with power.
out["bf"] = first_order(lens).bfl + sum(thickness for _, thickness, _ in ROWS[14:-1])
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
