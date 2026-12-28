"""US9599794B2/embodiment-2: wide-angle lens, 5 elements, 3.045 mm, f/1.4. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 3
EPD = 3.045 / 1.4
HALF_FIELD = 50.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-11.5199, 0.633953, (1.65, 21.4)),  # 1
    (-3.29534, 0.539549, None),
    (0.0, -0.26732, None),  # 3: stop
    (5.32819, 0.256081, (1.514, 56.8)),
    (2.90562, 0.214751, None),  # 5
    (5.76049, 2.25, (1.565, 58)),
    (-1.23591, 0.068369, None),
    (-1.22369, 0.44095, (1.65, 21.4)),
    (-1.42488, 0.43528, None),
    (20.15529, 0.531272, (1.583, 30.2)),  # 10
    (1.74207, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.369886, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    1: (-32.111489, 1.70448e-02, 8.58212e-03, -4.73154e-03, 1.82736e-03, -4.01244e-04, 4.4698e-05),
    2: (-29.043197, 5.44336e-02, -1.58941e-02, 8.98647e-03, 2.30323e-03, -3.78821e-03, 1.21091e-03),
    4: (20.538497, 2.3669e-01, -2.84178e-01, 1.97091e-01, -3.05007e-02, -4.55037e-02, 2.24753e-02),
    5: (2.893875, 1.25318e-01, -2.75917e-01, 2.44372e-01, -5.88377e-02, -6.05169e-02, 3.46406e-02),
    6: (7.796234, -1.94309e-02, 3.54828e-02, -9.14755e-02, -1.3404e-02, 1.12767e-01, -6.98898e-02),
    7: (0.0, 9.12064e-02, -3.25066e-02, 1.21732e-02, -7.31762e-04, -1.42096e-03, 4.50126e-04),
    8: (-0.529239, 2.85489e-02, 2.77193e-02, -7.88676e-04, -7.3992e-04, 2.04814e-04, 7.889e-05),
    9: (-0.595565, 2.23253e-02, 5.27678e-03, 5.95196e-03, -1.24426e-03, 1.84562e-04, -3.09911e-05),
    10: (-50.0, -8.9245e-02, 2.7823e-02, -8.37179e-03, -4.1736e-05, 6.66916e-04, -1.11326e-04),
    11: (-5.806512, -2.98001e-02, 5.5057e-03, -8.32298e-04, 4.58552e-05, 2.88566e-06, -3.94115e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
