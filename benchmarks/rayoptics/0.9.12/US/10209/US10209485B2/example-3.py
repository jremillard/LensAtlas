"""US10209485B2/example-3: miniature camera lens, 4 elements, 2.49 mm, f/2.1. RayOptics 0.9.12.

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
EPD = 2.49 / 2.1
HALF_FIELD = 42.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.142, None),  # 1: stop
    (1.176, 0.428, (1.5443, 55.86)),
    (3.913, 0.312, None),
    (-5.096, 0.221, (1.6503, 21.54)),
    (22.954, 0.18, None),  # 5
    (-3.62, 0.645, (1.5348, 55.66)),
    (-0.655, 0.052, None),
    (2.191, 0.367, (1.5348, 55.66)),
    (0.57, 0.313, None),
    (0.0, 0.21, (1.5168, 64.2)),  # 10
    (0.0, 0.59, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, 3.844e-03, -2.01e-01, 8.596e-01, -1.904e+00, 0.0, 0.0, 0.0),
    3: (0.0, -9.705e-02, -4.258e-01, 4.119e-01, -1.982e+00, 5.995e-01, 0.0, 0.0),
    4: (0.0, -5.671e-01, -1.065e+00, 3.7e+00, -9.742e+00, 1.279e+01, 0.0, 0.0),
    5: (63.57, -2.374e-01, -6.236e-01, 1.897e+00, -2.771e+00, 3.163e+00, -3.5e-01, 0.0),
    6: (0.0, 3.707e-01, -5.897e-01, 5.894e-01, -2.889e-01, 4.576e-02, 0.0, 0.0),
    7: (-4.189, -2.664e-01, 6.425e-01, -9.472e-01, 1.32e+00, -1.098e+00, 4.487e-01, -7.126e-02),
    8: (0.0, -5.021e-01, 4.282e-01, -3.894e-01, 2.952e-01, -1.319e-01, 3.033e-02, -2.807e-03),
    9: (-4.749, -2.388e-01, 2.114e-01, -1.569e-01, 7.762e-02, -2.385e-02, 4.043e-03, -2.842e-04),
}  # fmt: skip

ELEMENTS = {2: 4, 3: 6, 4: 8}  # number: front surface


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
