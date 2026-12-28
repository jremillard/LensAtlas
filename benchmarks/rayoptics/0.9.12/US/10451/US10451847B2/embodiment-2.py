"""US10451847B2/embodiment-2: miniature camera lens, 7 elements, 4.07 mm, f/1.78. RayOptics 0.9.12.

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
EPD = 4.07 / 1.78
HALF_FIELD = 40.03

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.266, None),  # 1: stop
    (2.304, 0.623, (1.747, 55.37)),
    (4.857, 0.069, None),
    (4.065, 0.285, (1.651, 21.51)),
    (3.265, 0.46, None),  # 5
    (-4.849, 0.21, (1.7976, 22.68)),
    (-6.946, 0.037, None),
    (10.023, 0.528, (1.5441, 56.12)),
    (-21.605, 0.378, None),
    (-33.852, 0.86, (1.5352, 56.12)),  # 10
    (-1.338, 0.04, None),
    (-6.737, 0.342, (1.5855, 29.91)),
    (41.56, 0.408, None),
    (-6.358, 0.311, (1.5352, 56.12)),
    (1.992, 0.5, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.257, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.34756, 5.977e-03, 5.0129e-03, -1.5523e-03, 7.4733e-04, 5.5604e-04, -1.2283e-04, -3.5839e-06),
    3: (-56.681, 7.0091e-03, -4.1679e-03, 2.9714e-03, 1.4619e-03, -1.0514e-03, 3.8858e-04, 3.3604e-04),
    4: (-31.825, -2.604e-02, 4.381e-04, 5.4784e-03, -2.9038e-03, 2.1631e-03, 5.811e-04, -3.3277e-04),
    5: (-4.7993, -8.0153e-03, -1.0782e-02, -2.7367e-04, -3.5337e-03, -1.9397e-03, -1.6238e-03, -2.9614e-04),
    6: (15.231, -2.1352e-02, -4.67e-02, -2.5889e-02, 2.7269e-03, 4.0399e-03, -6.2367e-03, 9.6607e-03),
    7: (28.022, -1.6334e-02, -3.8672e-02, -1.3736e-03, 7.0403e-03, 4.7815e-03, 1.8764e-03, -7.4854e-04),
    8: (18.137, -5.5474e-02, 1.3385e-02, 3.3996e-03, 5.5316e-05, -2.0056e-05, 7.9601e-05, -5.5123e-06),
    9: (100.01, -6.6638e-02, 3.2764e-03, 8.211e-04, -1.0262e-03, -3.4201e-04, 1.8754e-04, 2.2177e-04),
    10: (-99.813, -3.7189e-02, 9.9928e-04, -4.5182e-05, -1.3781e-03, 2.4379e-05, 6.9682e-05, 1.9075e-06),
    11: (-3.5491, -3.9787e-02, 1.7747e-02, -9.2347e-04, -4.246e-04, -2.8175e-05, 1.0146e-05, -8.759e-07),
    12: (2.8532, -1.7974e-02, 8.2291e-04, 5.1536e-04, -1.5331e-05, -4.3646e-05, -1.0985e-06, 1.2004e-06),
    13: (34.524, -6.7916e-03, -9.9331e-05, 6.1281e-05, 8.6937e-06, -9.7472e-07, -1.9539e-07, 2.237e-08),
    14: (1.3832, -3.9051e-03, 2.1603e-03, 1.6283e-05, -1.3833e-05, -7.3331e-07, 1.3796e-08, 7.1689e-09),
    15: (-9.9321, -2.5208e-02, 3.9608e-03, -5.1545e-04, 2.014e-05, 1.3711e-06, 3.9084e-08, -1.3941e-08),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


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
