"""US10330892B2/example-2: miniature camera lens, 8 elements, 7.75 mm, f/1.6. RayOptics 0.9.12.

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
EPD = 7.75 / 1.6
HALF_FIELD = 33.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.183, 1.15, (1.5443, 55.86)),  # 1
    (-25.354, 0.0, None),
    (0.0, 0.03, None),  # 3: stop
    (3.355, 0.3, (1.6503, 21.54)),
    (2.365, 0.711, None),  # 5
    (-26.314, 0.682, (1.5348, 55.66)),
    (-7.335, 0.05, None),
    (6.662, 0.525, (1.5348, 55.66)),
    (5.296, 0.458, None),
    (253.193, 0.539, (1.5348, 55.66)),  # 10
    (-111.646, 0.483, None),
    (-7.804, 0.6, (1.5443, 55.86)),
    (-3.067, 0.1, None),
    (-10.03, 1.378, (1.6503, 21.54)),
    (-16.894, 0.506, None),  # 15
    (23.658, 0.6, (1.5348, 55.66)),
    (2.901, 0.34, None),
    (0.0, 0.21, (1.5168, 64.2)),
    (0.0, 0.99, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (0.0, 8.793e-04, -1.165e-03, 2.353e-04, -2.895e-05, 0.0, 0.0, 0.0),
    2: (0.0, 2.599e-03, 1.321e-04, -1.247e-04, 3.136e-06, 0.0, 0.0, 0.0),
    4: (0.0, -4.097e-02, 1.088e-02, -2.047e-03, 1.494e-04, 0.0, 0.0, 0.0),
    5: (0.0, -5.283e-02, 1.271e-02, -3.129e-03, 4.074e-04, -3.393e-05, 0.0, 0.0),
    6: (0.0, 7.952e-03, -1.637e-03, 6.994e-04, -8.636e-05, 0.0, 0.0, 0.0),
    7: (0.0, -1.583e-03, 3.089e-04, 2.398e-05, 0.0, 0.0, 0.0, 0.0),
    8: (0.0, -2.056e-02, -9.921e-04, 1.162e-04, 0.0, 0.0, 0.0, 0.0),
    9: (0.0, -1.496e-02, -1.479e-03, -6.081e-05, 0.0, 0.0, 0.0, 0.0),
    10: (0.0, -1.407e-02, 2.758e-03, -8.92e-04, 7.522e-05, 0.0, 0.0, 0.0),
    11: (0.0, -1.929e-02, -3.824e-04, 1.511e-04, 0.0, 0.0, 0.0, 0.0),
    12: (0.0, -1.121e-02, -6.418e-04, -2.679e-05, 0.0, 0.0, 0.0, 0.0),
    13: (-1.747, 2.214e-03, 1.127e-03, -6.564e-04, 6.646e-05, 0.0, 0.0, 0.0),
    14: (0.0, 5.277e-03, 4.946e-04, -1.233e-03, 2.977e-04, -3.55e-05, 1.58e-06, 0.0),
    15: (0.0, 1.003e-02, -4.494e-03, 9.01e-04, -1.145e-04, 8.797e-06, -3.79e-07, 7.107e-09),
    16: (0.0, -3.113e-02, 1.036e-03, 3.938e-04, -5.178e-05, 2.672e-06, -5.858e-08, 3.59e-10),
    17: (-6.553, -2.25e-02, 2.651e-03, -2.41e-04, 1.448e-05, -4.749e-07, 6.35e-09, 0.0),
}  # fmt: skip

ELEMENTS = {4: 8, 5: 10, 6: 12, 7: 14, 8: 16}  # number: front surface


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
