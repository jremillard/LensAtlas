"""US12800883B2/table-9: wide-angle lens, 7 elements, 4.906 mm, f/2.04. RayOptics 0.9.12.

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
EPD = 4.906 / 2.04
HALF_FIELD = 64.6

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -5.373, None),  # 1: stop
    (-55.699, 2.001, (1.5891, 61.25)),
    (2.851, 1.734, None),
    (-8.145, 0.953, (1.81, 41)),
    (-55.727, 0.554, None),  # 5
    (10.68, 1.386, (1.7725, 49.61)),
    (-8.445, 0.487, None),
    (21.903, 1.599, (1.5891, 61.25)),
    (-10.083, 0.271, None),
    (6.785, 2.823, (1.5928, 68.35)),  # 10
    (-3.603, 0.0, None),
    (-3.603, 0.691, (1.7847, 25.72)),
    (29.222, 1.515, None),
    (-76.806, 2.936, (1.5891, 61.16)),
    (-19.73, 0.225, None),  # 15
    (0.0, 0.7, (1.5168, 64.21)),
    (0.0, 2.416, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A22
    4: (-1.6311, -2.2866e-03, -1.7002e-02, 1.5775e-02, -6.6816e-03, 8.1778e-04, 3.6166e-04, -1.5709e-04, 2.3333e-05, -1.2549e-06, 0.0),
    5: (121.76, -5.3236e-03, -3.6771e-03, 6.7016e-03, -5.8538e-03, 2.9835e-03, -9.1188e-04, 1.6444e-04, -1.6121e-05, 6.6229e-07, 0.0),
    14: (66.028, -6.3592e-04, -8.5887e-03, 5.4286e-03, -2.1621e-03, 5.4055e-04, -8.4622e-05, 8.0058e-06, -4.1679e-07, 9.154e-09, 0.0),
    15: (11.005, -5.3457e-03, 2.0403e-04, -1.293e-04, 5.232e-05, -1.2281e-05, 1.8139e-06, -1.6992e-07, 9.7276e-09, -3.0881e-10, 4.1537e-12),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12, 7: 14}  # number: front surface


def build(table, epd, angle=0.0, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(
        osp, key=["object", "angle"], value=angle, flds=[0.0, angle], is_wide_angle=True
    )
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
