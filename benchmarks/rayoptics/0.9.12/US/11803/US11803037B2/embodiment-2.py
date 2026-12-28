"""US11803037B2/embodiment-2: wide-angle lens, 5 elements, 3.088 mm, f/2.08. RayOptics 0.9.12.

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
EPD = 3.088 / 2.08
HALF_FIELD = 47.3

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.16, None),  # 1: stop
    (1.715, 0.368, (1.5444, 55.82)),
    (3.481, 0.25, None),
    (6.507, 0.273, (1.6613, 20.37)),
    (4.183, 0.153, None),  # 5
    (-25.392, 0.56, (1.6074, 56.65)),
    (-2.243, 0.57, None),
    (3.126, 0.368, (1.6359, 23.82)),
    (9.257, 0.301, None),
    (6.103, 0.422, (1.6153, 25.94)),  # 10
    (1.279, 0.5, None),
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.18, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    2: (2.0304, -9.5511e-02, 6.9334e-01, -7.0999e+00, 4.2053e+01, -1.5652e+02, 3.6596e+02, -5.2243e+02, 4.157e+02, -1.4139e+02),
    3: (9.6049, -6.9244e-02, -1.4349e-01, 7.8004e-01, -3.7721e+00, 1.1323e+01, -2.326e+01, 3.0625e+01, -2.3746e+01, 7.9387e+00),
    4: (-68.092, -1.772e-01, -4.1031e-01, 3.2528e+00, -2.093e+01, 8.0371e+01, -1.9343e+02, 2.8386e+02, -2.3235e+02, 8.0725e+01),
    5: (-16.109, -1.3289e-01, 1.8303e-03, -2.8593e-01, 1.203e+00, -3.6198e+00, 6.8988e+00, -7.3529e+00, 3.9368e+00, -8.0978e-01),
    6: (99.0, -2.1305e-02, -2.0136e-01, 9.4597e-01, -2.4541e+00, 3.5744e+00, -2.517e+00, 5.4507e-01, 2.2919e-01, -1.006e-01),
    7: (-0.62396, -4.9585e-02, -3.3879e-01, 1.3579e+00, -3.5554e+00, 6.4064e+00, -7.5839e+00, 5.6057e+00, -2.3039e+00, 4.0056e-01),
    8: (2.9339, 1.4878e-01, -4.5373e-01, 4.1443e-01, -3.0304e-01, 1.0133e-01, 5.4178e-02, -7.7572e-02, 3.2621e-02, -4.7734e-03),
    9: (19.442, 3.7718e-01, -6.2497e-01, 4.4297e-01, -1.7445e-01, 1.8184e-02, 1.5549e-02, -7.2357e-03, 1.2444e-03, -7.8754e-05),
    10: (4.1732, -2.1516e-01, -6.2208e-03, 1.0118e-01, -7.2946e-02, 2.9391e-02, -7.4244e-03, 1.1386e-03, -9.508e-05, 3.2351e-06),
    11: (-5.9945, -1.817e-01, 1.2585e-01, -8.1038e-02, 4.2867e-02, -1.5274e-02, 3.4054e-03, -4.559e-04, 3.3583e-05, -1.0479e-06),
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
