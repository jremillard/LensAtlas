"""US12782681B2/example-6: wide-angle lens, 6 elements, 2.945 mm, f/2.57. RayOptics 0.9.12.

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
EPD = 2.945 / 2.57
HALF_FIELD = 52.76

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-2.624, 0.4, (1.53504, 55.7)),  # 1
    (-6.036, 0.72, None),
    (0.0, 0.13, None),  # 3: stop
    (-8.191, 0.66, (1.53504, 55.7)),
    (-2.039, 0.32, None),  # 5
    (7.725, 1.21, (1.53504, 55.7)),
    (-2.594, 0.28, None),
    (-0.843, 0.35, (1.6707, 19.3)),
    (-1.269, 0.1, None),
    (3.121, 0.85, (1.5439, 56)),  # 10
    (64.912, 0.23, None),
    (2.437, 0.55, (1.6707, 19.3)),
    (1.439, 0.6, None),
    (0.0, 0.5, (1.51633, 64.1)),
    (0.0, 0.4, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12
    1: (-10.0, 6.03554e-02, -1.59995e-02, 2.99761e-03, -2.94646e-04, 1.17489e-05),
    2: (-9.96687, 1.33583e-01, -3.64447e-02, 2.32001e-02, -1.21158e-02, 3.96097e-03),
    4: (0.0, -7.63143e-02, -3.08724e-02, -2.90072e-02, -2.44607e-02, 0.0),
    5: (0.0, -7.2844e-02, -1.77884e-02, 1.38527e-02, -2.51818e-02, 0.0),
    6: (0.0, -3.11454e-02, 1.41508e-02, -6.95509e-03, -3.06658e-05, 0.0),
    7: (0.0, -4.49178e-02, 1.48582e-02, -5.71955e-03, 2.46606e-04, 0.0),
    8: (-1.87509, 5.63301e-03, 2.49331e-02, -8.76314e-03, 1.18459e-03, 0.0),
    9: (-1.54008, 7.3624e-02, -2.05254e-02, 8.26123e-03, -1.1472e-03, 0.0),
    10: (-8.66931, 1.10526e-02, -6.33933e-03, -1.89969e-04, 8.46076e-05, 0.0),
    11: (626.56, 5.48271e-02, -2.1099e-02, 2.7263e-03, -1.5554e-04, 0.0),
    12: (-0.37667, -8.12549e-02, 3.99403e-03, 9.77794e-04, -1.72885e-04, 6.42501e-06),
    13: (-3.16175, -4.63295e-02, 7.65771e-03, -6.88444e-04, 3.3971e-05, -7.98143e-07),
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
# From surface 13, the last one with power, with the plates as thickness / index.
out["bf"] = first_order(lens).bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[12:-1])
)
out["ih"] = chief_ray_height(lens)
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
