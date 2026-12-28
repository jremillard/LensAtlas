"""US10739564B2/table-2: miniature camera lens, 5 elements, 3.354 mm, f/1.8. RayOptics 0.9.12.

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
EPD = 3.354 / 1.8
HALF_FIELD = 40.695

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.376, None),  # 1: stop
    (1.228, 0.573, (1.5441, 56.12)),
    (4.609, 0.078, None),
    (157.569, 0.201, (1.6614, 20.41)),
    (6.255, 0.377, None),  # 5
    (-6.05, 0.258, (2.024, 20.41)),
    (-8.049, 0.32, None),
    (-5.977, 0.581, (1.5441, 56.12)),
    (-0.962, 0.313, None),
    (-2.624, 0.295, (1.5352, 56.12)),  # 10
    (1.522, 0.329, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.469, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.022715, -1.4757e-02, 1.1203e-01, -4.4188e-01, 1.0203e+00, -1.4794e+00, 1.2352e+00, -5.0464e-01),
    3: (-57.623, 8.79e-03, -3.381e-01, 1.4926e+00, -3.9812e+00, 6.2918e+00, -5.3641e+00, 1.8304e+00),
    4: (-7.8407, -4.7472e-02, 1.8389e-01, 3.8677e-02, -2.2352e-01, 2.0831e-01, 5.8972e-02, -1.1034e-01),
    5: (38.51, -4.9444e-02, 1.319e+00, -7.6279e+00, 2.9276e+01, -6.4191e+01, 7.5351e+01, -3.6835e+01),
    6: (57.425, -2.3239e-01, 5.6298e-01, -4.0021e+00, 1.6503e+01, -3.8501e+01, 4.7671e+01, -2.4281e+01),
    7: (-3.7517, -1.7318e-01, -3.7778e-02, 3.786e-01, -1.1212e+00, 1.5877e+00, -9.7466e-01, 1.7741e-01),
    8: (-7.6776, -7.6583e-02, 1.1822e-01, -1.845e-01, 1.8399e-01, -9.1175e-02, 2.1364e-02, -1.8989e-03),
    9: (-1.0029, 2.5149e-01, -2.526e-01, 2.4027e-01, -1.3001e-01, 4.087e-02, -7.1651e-03, 5.4142e-04),
    10: (-14.985, -9.2344e-02, 3.8552e-02, -6.5874e-03, 1.0395e-03, -2.207e-04, 3.1058e-05, -1.7088e-06),
    11: (-13.453, -8.7717e-02, 4.3906e-02, -1.9056e-02, 5.2653e-03, -9.0575e-04, 8.7475e-05, -3.4368e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10}  # number: front surface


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
