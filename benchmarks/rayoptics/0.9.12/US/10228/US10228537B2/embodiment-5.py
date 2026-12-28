"""US10228537B2/embodiment-5: miniature camera lens, 5 elements, 1.729 mm, f/2. RayOptics 0.9.12.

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
EPD = 1.729 / 2
HALF_FIELD = 42.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.026, None),  # 1: stop
    (2.708692518, 0.299, (1.544, 55.96)),
    (-1.474238682, 0.0, None),
    (0.0, 0.025, None),
    (5.444190462, 0.175, (1.642, 22.46)),  # 5
    (1.024711619, 0.065, None),
    (1.280081916, 0.186, (1.642, 22.46)),
    (2.6270031, 0.097, None),
    (-0.971730002, 0.4, (1.544, 55.96)),
    (-0.596299142, 0.05, None),  # 10
    (0.508619357, 0.176, (1.584, 29.88)),
    (0.366217972, 0.211, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.669, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-32.84979, 4.820125e-01, -2.045291e+01, 3.514838e+02, -3.530231e+03, 1.915886e+04, -5.172143e+04, 5.131019e+04),
    3: (5.359429, 2.238068e+00, -3.837246e+01, 4.109675e+02, -3.148632e+03, 1.519854e+04, -4.062298e+04, 4.450824e+04),
    5: (-50.45223, 1.425194e+00, -2.690386e+01, 2.900488e+02, -2.834717e+03, 1.793957e+04, -6.165771e+04, 8.26708e+04),
    6: (-5.044855, -1.416498e+00, 2.434123e+01, -2.731889e+02, 1.690838e+03, -6.425901e+03, 1.179687e+04, -6.87303e+03),
    7: (-8.2703, -1.654469e+00, 2.64976e+01, -4.024263e+02, 3.63832e+03, -1.856781e+04, 4.68611e+04, -4.509548e+04),
    8: (13.12028, 1.108558e+00, -2.341422e+01, 1.911254e+02, -9.435728e+02, 2.718236e+03, -4.068423e+03, 2.351273e+03),
    9: (-1.355578, 3.605677e+00, -2.1192e+01, 2.897087e+01, 4.223111e+02, -2.289505e+03, 4.597387e+03, -3.433354e+03),
    10: (-5.915311, -1.18507e+00, -9.424834e-01, 5.69906e+01, -4.429835e+02, 1.604327e+03, -2.638633e+03, 1.607592e+03),
    11: (-2.04409, -1.545346e+00, -4.904282e+00, 4.396436e+01, -1.721603e+02, 3.773337e+02, -4.2908e+02, 1.941563e+02),
    12: (-1.962765, -2.603215e+00, 7.32242e+00, -1.656193e+01, 2.593742e+01, -2.497098e+01, 1.301351e+01, -2.840411e+00),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 5, 3: 7, 4: 9, 5: 11}  # number: front surface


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
