"""US12411309B2/embodiment-2: camera lens, 6 elements, 15.128 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 15.128 / 1.6
HALF_FIELD = 16.905

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -9.076, None),  # 1: stop
    (17.051, 2.465, (1.8017, 40.63)),
    (10.937, 6.744, None),
    (-200.0, 2.465, (1.6204, 60.37)),
    (-11.417, 0.029, None),  # 5
    (11.552, 4.0, (1.6204, 60.37)),
    (-45.674, 0.002, None),
    (-45.674, 0.841, (1.7552, 27.55)),
    (10.296, 0.579, None),
    (15.083, 1.99, (1.7995, 42.25)),  # 10
    (800.0, 7.42, None),
    (-7.5, 0.992, (1.5806, 60.08)),
    (-15.2, 0.6, None),
    (0.0, 0.5, (1.5233, 54.52)),
    (0.0, 0.8, None),  # 15
    (0.0, 0.5, (1.5168, 64.17)),
    (0.0, 0.104, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (-4.0893, -2.3688e-04, -4.2406e-06, 4.6263e-08, -3.5705e-09, 1.8138e-10, -4.9541e-12, 6.2628e-14, -2.5233e-16, 0.0),
    3: (2.2397, -5.323e-04, -5.0214e-06, -7.715e-07, 1.1344e-07, -1.0571e-08, 5.955e-10, -2.0308e-11, 3.8241e-13, -3.0984e-15),
    12: (-8.7189, 3.1136e-03, -2.9717e-04, 3.5119e-05, -3.3458e-06, 2.1717e-07, -9.2722e-09, 2.5189e-10, -3.9478e-12, 2.6939e-14),
    13: (-199.0, 6.7294e-04, 7.4657e-04, -1.7164e-04, 2.4976e-05, -2.4096e-06, 1.5259e-07, -6.0625e-09, 1.3642e-10, -1.3144e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
