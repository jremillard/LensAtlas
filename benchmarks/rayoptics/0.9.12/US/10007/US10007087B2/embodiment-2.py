"""US10007087B2/embodiment-2: miniature camera lens, 3 elements, 2.571 mm, f/1. RayOptics 0.9.12.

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
EPD = 2.571 / 1
HALF_FIELD = 42.4978

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (4.271261931, 5.258, (1.661, 20.4)),  # 1
    (1.203848674, 3.339, None),
    (0.0, 0.0, None),  # 3: stop
    (5.905952835, 2.742, (1.565, 58)),
    (-6.074534252, 0.664, None),  # 5
    (2.430010403, 3.131, (1.565, 58)),
    (-2.021197172, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.0, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.37291, 4.406133e-06, 1.980339e-05, -3.233368e-07, -2.930434e-09),
    2: (-2.181644, 9.695328e-02, -3.289736e-03, -2.54499e-03, 1.009121e-03),
    4: (3.263455, -7.614278e-03, -9.257035e-03, 5.90094e-03, -1.648841e-03),
    5: (5.704705, -3.447282e-02, 1.055043e-02, -2.075685e-03, 1.63472e-04),
    6: (-6.959657, 1.105146e-02, -4.585929e-03, 8.335412e-04, -9.322311e-05),
    7: (-6.843423, 5.766379e-03, -1.369451e-03, -3.540751e-05, 4.816265e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 4, 3: 6}  # number: front surface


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
