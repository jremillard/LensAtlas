"""US11391928B2/embodiment-5: telephoto lens, 6 elements, 28 mm, f/3.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 11
EPD = 28 / 3.2
HALF_FIELD = 10.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (7.811, 2.314, (1.544, 56)),  # 1
    (-24.795, 0.12, None),
    (1731.454, 1.17, (1.679, 18.4)),
    (-231.813, 0.08, None),
    (-26.05, 0.55, (1.566, 37.4)),  # 5
    (8.332, 0.978, None),
    (-16.159, 0.38, (1.544, 56)),
    (-19.983, 0.21, None),
    (-6.171, 0.851, (1.686, 18.4)),
    (-7.489, -0.13, None),  # 10
    (0.0, 0.22, None),  # 11: stop
    (3.034, 0.786, (1.544, 56)),
    (3.529, 12.0, None),
    (0.0, 0.452, (1.517, 64.2)),
    (0.0, 8.019, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    1: (-0.23147, 2.1259e-04, -4.3715e-05, 3.5521e-06, -1.6259e-07, 3.8467e-09, -2.8763e-11, 0.0),
    2: (6.7255, -6.3046e-05, 2.0961e-04, -2.0167e-05, 1.0924e-06, -2.7358e-08, 1.9506e-10, 0.0),
    3: (50.0, -3.4086e-03, 7.1214e-04, -7.553e-05, 4.5908e-06, -1.43e-07, 1.7141e-09, 0.0),
    4: (-90.0, -4.5157e-03, 1.4865e-03, -2.0392e-04, 1.556e-05, -5.8842e-07, 8.3962e-09, 0.0),
    5: (30.101, 2.635e-04, 7.2489e-04, -1.0642e-04, 8.1309e-06, -2.3765e-07, -1.4457e-09, 1.2117e-10),
    6: (0.89953, -9.0285e-04, -3.5519e-06, 1.4668e-06, -3.1327e-08, -1.1008e-08, 3.8209e-10, 0.0),
    7: (-7.4086, 1.136e-03, -4.7235e-05, -5.5495e-07, 3.0736e-07, 2.2358e-08, -1.0182e-09, 0.0),
    8: (18.177, 5.9086e-04, 1.5489e-04, -2.1967e-05, 3.7425e-06, -3.5264e-07, 2.153e-08, -5.675e-10),
    9: (-25.023, 1.0718e-03, 4.6957e-04, -8.4713e-05, 8.6154e-06, -4.5942e-07, 1.406e-08, -2.3538e-10),
    10: (-26.861, 8.9789e-04, 1.952e-04, -1.3202e-05, -2.2639e-06, 5.0799e-07, -3.2744e-08, 7.6556e-10),
    12: (-4.5765, 4.2825e-03, -1.2708e-03, 1.7548e-04, -1.8575e-05, 1.254e-06, -4.6314e-08, 7.1115e-10),
    13: (-6.813, 6.5768e-03, -1.7848e-03, 2.6443e-04, -2.8937e-05, 2.0319e-06, -7.9532e-08, 1.3113e-09),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 7, 5: 9, 6: 12}  # number: front surface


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
