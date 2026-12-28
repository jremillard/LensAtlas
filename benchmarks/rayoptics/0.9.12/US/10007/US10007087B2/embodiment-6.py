"""US10007087B2/embodiment-6: miniature camera lens, 3 elements, 3.082 mm, f/1.2. RayOptics 0.9.12.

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
EPD = 3.082 / 1.2
HALF_FIELD = 37.5014

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (8.451792631, 6.6, (1.661, 20.4)),  # 1
    (1.88578579, 0.72, None),
    (0.0, 0.199, None),  # 3: stop
    (-4.815685, 1.97, (1.565, 58)),
    (-2.158486799, 0.05, None),  # 5
    (5.88301062, 3.617, (1.565, 58)),
    (-2.718111194, 0.45, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 1.46, None),
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    1: (1.071376, 4.557584e-04, -1.007855e-06, -1.913423e-07, 7.463069e-09),
    2: (-3.009289, 7.982988e-02, 1.876881e-02, -1.760032e-02, 1.401816e-02),
    4: (-0.1656042, -1.933086e-02, -6.401879e-03, 2.776717e-03, -4.199053e-03),
    5: (0.2232099, -8.774677e-04, 1.097382e-03, -1.633159e-04, -2.868232e-06),
    6: (-18.46543, 7.97992e-03, -7.680794e-04, 4.469766e-05, -1.482013e-06),
    7: (-3.746334, -5.107393e-03, 1.146848e-03, -8.935869e-05, 2.06372e-06),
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
