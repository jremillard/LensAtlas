"""US9335519B2/embodiment-3: miniature camera lens, 6 elements, 3.41 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.41 / 2.4
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.05912, None),  # 1: stop
    (2.03774, 0.504114, (1.524, 47.8)),
    (-53.2299, 0.050798, None),
    (6.50028, 0.3, (1.575, 47.8)),
    (4.0503, 0.47039, None),  # 5
    (-1.72763, 0.3, (1.64, 23.3)),
    (-61.6424, 0.067145, None),
    (5.34394, 0.865222, (1.514, 56.8)),
    (-4.28118, 0.243233, None),
    (-12.1187, 1.19908, (1.565, 58)),  # 10
    (-0.89933, 0.050112, None),
    (2.07544, 0.47314, (1.534, 41.7)),
    (0.63011, 0.7, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.532978, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (1.936588, 5.90895e-03, 1.69244e-02, -6.12407e-02, 2.97713e-02, 9.78906e-02, -1.34469e-01),
    3: (19.33356, 5.35827e-02, -8.64894e-02, -1.22063e-02, -1.58699e-02, 1.24832e-01, -6.20907e-02),
    4: (48.592119, -8.9844e-02, -9.91406e-02, -4.88843e-02, -4.04138e-03, 1.59812e-01, -7.2276e-02),
    5: (-43.590693, -7.26602e-02, -1.09722e-01, -2.23991e-02, 1.08221e-02, 3.05786e-02, -3.8937e-02),
    6: (0.716691, -5.71111e-02, -6.64288e-02, -9.24151e-02, -8.325e-02, -6.32016e-02, -1.87632e-02),
    7: (-50.0, -1.48507e-02, 5.3703e-03, -7.60089e-03, -2.61979e-03, -6.42978e-03, 2.98043e-03),
    8: (10.711384, -7.32757e-02, -1.32611e-02, -9.14617e-04, 1.55205e-04, 1.75863e-03, -3.97897e-03),
    9: (-4.804501, -5.87424e-02, -1.14501e-02, 1.19484e-03, -7.57506e-04, 6.95375e-04, -2.73595e-04),
    10: (40.437904, -4.87186e-02, -1.59637e-03, 1.05361e-02, -6.56392e-04, -6.07307e-04, 8.94984e-05),
    11: (-3.109042, -6.06828e-02, 9.63587e-03, 9.57497e-04, -3.12971e-04, 2.72536e-04, -5.00824e-05),
    12: (-30.301182, -3.35131e-02, 6.27372e-03, 5.44723e-04, -1.09827e-03, 3.13537e-04, -3.13632e-05),
    13: (-3.660591, -4.46215e-02, 1.08334e-02, -2.82853e-03, 2.44451e-04, 1.3023e-05, -2.75434e-06),
}  # fmt: skip

ELEMENTS = {1: 2, 2: 4, 3: 6, 4: 8, 5: 10, 6: 12}  # number: front surface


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
