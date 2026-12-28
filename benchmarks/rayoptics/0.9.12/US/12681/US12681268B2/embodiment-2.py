"""US12681268B2/embodiment-2: wide-angle lens, 6 elements, 1.94 mm, f/2.2. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json
import math

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec
from rayoptics.raytr import trace
from rayoptics.raytr.traceerror import TraceError

WAVELENGTH = 587.5618  # nm
STOP = 5
EPD = 1.94 / 2.2
HALF_FIELD = 54.8

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-1.879, 0.229, (1.5444, 56)),  # 1
    (-46.974, 0.121, None),
    (1.078, 0.281, (1.5876, 29)),
    (1.416, 0.293, None),
    (0.0, -0.022, None),  # 5: stop
    (3.247, 0.47, (1.5444, 56)),
    (-1.972, 0.141, None),
    (6.837, 0.237, (1.661, 20.53)),
    (3.1, 0.269, None),
    (-2.192, 0.696, (1.5444, 56)),  # 10
    (-0.543, 0.04, None),
    (1.888, 0.347, (1.6153, 26)),
    (0.553, 0.583, None),
    (0.0, 0.11, (1.5168, 64.17)),
    (0.0, 0.434, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (-38.699, 5.7281e-01, -9.5623e-01, 1.1697e+00, -4.4408e-01, -1.1286e+00, 2.1888e+00, -1.7825e+00, 7.214e-01, -1.1715e-01),
    2: (99.0, 1.4955e+00, -5.5489e+00, 2.0609e+01, -6.0709e+01, 1.2725e+02, -1.7696e+02, 1.5339e+02, -7.6806e+01, 1.8321e+01),
    3: (-3.7344, 3.7673e-01, -2.4688e+00, 1.0184e+01, -3.9554e+01, 1.1203e+02, -2.0443e+02, 2.0855e+02, -8.2495e+01, -8.2229e+00),
    4: (3.6053, -2.9266e-01, 4.9311e-01, -1.6355e+01, 2.108e+02, -1.7013e+03, 8.4059e+03, -2.4727e+04, 3.9709e+04, -2.679e+04),
    6: (1.8398, -1.3422e-02, 3.5151e-01, -8.697e+00, 1.1835e+02, -1.0485e+03, 5.9089e+03, -2.0364e+04, 3.8914e+04, -3.152e+04),
    7: (1.2207, -4.4249e-01, 8.8313e-01, -3.6727e+00, 1.3721e+00, 1.2724e+02, -9.2277e+02, 3.0111e+03, -4.8436e+03, 3.0991e+03),
    8: (38.833, -7.33e-01, 8.6403e-01, 1.2975e-01, -2.8632e+01, 2.2197e+02, -8.494e+02, 1.7868e+03, -1.9754e+03, 8.9631e+02),
    9: (-2.3306, -3.6759e-01, 5.9764e-01, -1.3198e+00, 2.5034e+00, 6.3238e-01, -1.494e+01, 3.0525e+01, -2.6333e+01, 8.5729e+00),
    10: (-0.24247, 1.1164e-03, 3.3433e-01, -1.1659e+00, 2.7016e+00, -1.8431e+00, -2.9791e+00, 6.0484e+00, -3.887e+00, 8.6909e-01),
    11: (-1.2013, 1.4104e+00, -5.962e+00, 1.7421e+01, -3.446e+01, 4.513e+01, -3.7671e+01, 1.9131e+01, -5.3798e+00, 6.4244e-01),
    12: (-3.5146, -1.0636e-01, -1.6919e-01, 4.7091e-01, -5.7291e-01, 4.0906e-01, -1.7899e-01, 4.7179e-02, -6.8807e-03, 4.2661e-04),
    13: (-5.2189, -6.0449e-02, -2.7468e-02, 7.1627e-02, -6.4142e-02, 3.2282e-02, -9.7692e-03, 1.7573e-03, -1.7296e-04, 7.1636e-06),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
