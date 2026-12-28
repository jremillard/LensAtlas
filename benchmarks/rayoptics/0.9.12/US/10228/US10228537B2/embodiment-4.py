"""US10228537B2/embodiment-4: miniature camera lens, 5 elements, 1.722 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 1.722 / 1.8
HALF_FIELD = 42.5002

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.011, None),  # 1: stop
    (2.091412284, 0.295, (1.544, 55.96)),
    (-2.072142922, 0.0, None),
    (0.0, 0.025, None),
    (3.753365086, 0.175, (1.642, 22.46)),  # 5
    (0.920782802, 0.07, None),
    (1.114168676, 0.19, (1.642, 22.46)),
    (2.48013416, 0.103, None),
    (-0.9281101, 0.369, (1.544, 55.96)),
    (-0.686282559, 0.05, None),  # 10
    (0.456205611, 0.175, (1.584, 29.88)),
    (0.375080677, 0.203, None),
    (0.0, 0.21, (1.517, 64.13)),
    (0.0, 0.673, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.950723, -1.197605e-01, -2.435654e-01, -1.715377e+01, 2.747782e+02, -2.129839e+03, 7.687053e+03, -1.076907e+04),
    3: (9.103395, -9.892352e-01, 5.919625e+01, -9.603301e+02, 7.804978e+03, -3.548852e+04, 8.560111e+04, -8.541082e+04),
    5: (-57.8737, -1.054903e+00, 4.344479e+01, -6.054026e+02, 4.155566e+03, -1.62636e+04, 3.431336e+04, -3.105347e+04),
    6: (-4.98661, -1.668044e+00, 1.821918e+01, -5.657275e+01, -3.891625e+02, 3.418535e+03, -1.04401e+04, 1.169574e+04),
    7: (-7.198296, -1.114269e+00, 8.343382e+00, -1.220607e+02, 1.244095e+03, -6.263706e+03, 1.414815e+04, -1.156356e+04),
    8: (14.17549, 1.151068e+00, -1.46516e+01, 3.73692e+01, 1.874445e+02, -1.542361e+03, 3.915368e+03, -3.531158e+03),
    9: (-1.400473, 3.587332e+00, -1.368882e+01, -2.983834e+01, 4.961881e+02, -1.77754e+03, 2.833025e+03, -1.790455e+03),
    10: (-5.053041, -1.001727e+00, -5.205602e+00, 1.092455e+02, -6.961878e+02, 2.142875e+03, -3.087899e+03, 1.667098e+03),
    11: (-2.381832, -1.967152e+00, -1.501052e-01, 2.519714e+01, -1.171926e+02, 2.48182e+02, -2.524856e+02, 9.966209e+01),
    12: (-1.864722, -3.000915e+00, 9.793078e+00, -2.382153e+01, 3.737966e+01, -3.56508e+01, 1.890907e+01, -4.345413e+00),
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
