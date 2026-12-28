"""US11262547B2/embodiment-2: miniature camera lens, 7 elements, 4.941 mm, f/2. RayOptics 0.9.12.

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
EPD = 4.941 / 2
HALF_FIELD = 38.465

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.203, None),  # 1: stop
    (2.387, 0.411, (1.5444, 55.82)),
    (4.028, 0.055, None),
    (3.118, 0.428, (1.5444, 55.82)),
    (8.832, 0.321, None),  # 5
    (-32.106, 0.619, (1.8211, 24.06)),
    (21.793, 0.108, None),
    (83.358, 0.465, (1.661, 20.53)),
    (46.334, 0.428, None),
    (4.907, 0.396, (1.6359, 23.82)),  # 10
    (2.501, 0.062, None),
    (2.2, 0.48, (1.5444, 55.82)),
    (3.903, 0.13, None),
    (2.033, 1.02, (1.5346, 55.69)),
    (1.663, 0.535, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.558, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-0.070359, -2.5845e-02, -3.5086e-03, -1.1259e-02, -7.5732e-04, 1.3174e-03, 1.7624e-03, -8.6374e-04),
    3: (-64.561, -6.1365e-02, 3.0544e-02, -1.5205e-02, 8.0015e-03, -1.1119e-03, 3.7671e-04, -5.6885e-04),
    4: (2.6918, -1.3704e-01, 8.0334e-02, -2.3629e-02, 1.0635e-02, -6.3754e-03, 3.2238e-03, -1.6473e-03),
    5: (-82.427, -6.3298e-02, -1.1056e-02, 5.766e-02, -9.1561e-02, 7.6259e-02, -3.1781e-02, 4.9459e-03),
    6: (-38.623, -1.0295e-01, 9.2422e-02, -1.489e-01, 1.818e-01, -1.1741e-01, 3.8976e-02, -5.1391e-03),
    7: (-1702.9, -1.2315e-01, 1.1942e-01, -1.7919e-01, 1.8103e-01, -1.0234e-01, 2.8522e-02, -3.1594e-03),
    8: (-566.96, -1.3164e-01, 1.067e-01, -1.0791e-01, 5.2711e-02, -1.3689e-02, 1.1833e-03, -3.3614e-04),
    9: (422.74, -4.3333e-02, 4.3531e-02, -3.4181e-02, 1.2186e-02, 8.6023e-04, -1.6844e-03, 3.8619e-04),
    10: (-380.01, 7.4242e-03, -1.6565e-02, 3.8214e-02, -4.1812e-02, 1.8871e-02, -3.9099e-03, 2.7968e-04),
    11: (-14.576, -9.7239e-02, 5.6321e-02, 1.5669e-02, -3.26e-02, 1.4302e-02, -2.7023e-03, 1.9137e-04),
    12: (-4.9899, 1.2291e-02, -1.0193e-01, 9.0774e-02, -4.1335e-02, 9.7973e-03, -1.1598e-03, 5.5262e-05),
    13: (-163.92, 7.0837e-02, -1.2632e-01, 7.5907e-02, -2.528e-02, 4.7331e-03, -4.5835e-04, 1.7741e-05),
    14: (-8.4647, -1.5118e-01, 4.7477e-02, -5.0419e-03, -1.8751e-04, 8.7072e-05, -6.983e-06, 1.797e-07),
    15: (-2.8521, -9.1532e-02, 3.5452e-02, -8.2841e-03, 1.1635e-03, -9.671e-05, 4.4061e-06, -8.534e-08),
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
