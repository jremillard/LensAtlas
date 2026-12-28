"""US10042142B2/embodiment-4: miniature camera lens, 3 elements, 6.416 mm, f/1. RayOptics 0.9.12.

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
EPD = 6.416 / 1
HALF_FIELD = 32.501

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.046347377, 8.0, (1.661, 20.4)),  # 1
    (3.535356657, 13.117, None),
    (0.0, 0.0, None),  # 3: stop
    (27.0379288, 8.479, (1.565, 58)),
    (-11.37099983, 3.031, None),  # 5
    (5.582541551, 7.396, (1.565, 58)),
    (-8.475880889, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 0.757, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (-0.4740306, -1.63208e-06, 1.255194e-06, -2.867328e-09, -3.096405e-11),
    2: (-1.388774, 1.71365e-03, 9.695906e-05, -3.764289e-06, 5.979364e-08),
    4: (31.63361, -9.42204e-04, -1.968554e-05, -5.626586e-07, -2.742033e-08),
    5: (1.984431, -1.100055e-03, 4.092379e-05, -1.063916e-06, 1.276217e-08),
    6: (-4.1617, 1.285234e-03, -3.727048e-05, 8.400997e-07, -9.724898e-09),
    7: (-30.871, 2.157359e-03, -9.056699e-05, 1.970224e-06, -2.345972e-08),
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
