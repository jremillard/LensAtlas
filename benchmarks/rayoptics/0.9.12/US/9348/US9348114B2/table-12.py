"""US9348114B2/table-12: miniature camera lens, 6 elements, 4.567 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 4.567 / 2.4
HALF_FIELD = 40.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.25646, None),  # 1: stop
    (1.8681, 0.795632, (1.55, 56.5)),
    (7.43656, 0.395869, None),
    (-2.37135, 0.3, (1.64, 23.3)),
    (-4.80223, 0.05, None),  # 5
    (14.35145, 0.471207, (1.565, 58)),
    (-5.34067, 0.05, None),
    (7.32868, 0.3, (1.514, 56.8)),
    (4.68469, 0.717965, None),
    (-17.2249, 0.426529, (1.64, 23.3)),  # 10
    (-3.12553, 0.8286, None),
    (-2.63552, 0.3, (1.583, 30.2)),
    (5.27993, 0.4, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.173824, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-1.137748, 2.34852e-02, -3.82599e-03, 1.17417e-02, -1.00391e-02, 0.0, 0.0),
    3: (5.477354, -1.22926e-02, -3.01644e-02, 5.50823e-03, -1.92556e-02, 0.0, 0.0),
    4: (-3.540541, 1.21579e-02, -6.08856e-02, 3.03345e-02, -1.30415e-02, 0.0, 0.0),
    5: (-49.999998, 1.31131e-03, 2.87494e-03, 2.78772e-03, 9.37523e-03, 0.0, 0.0),
    6: (-3.791064, -1.50183e-02, -4.47163e-03, 4.58034e-03, 8.10034e-04, 0.0, 0.0),
    7: (0.283189, 6.91832e-03, -1.87602e-03, 2.21338e-03, 1.03394e-03, 0.0, 0.0),
    8: (-49.389846, -1.69831e-02, 1.93845e-03, 6.55558e-04, -6.26094e-05, 0.0, 0.0),
    9: (-32.176759, -1.586e-02, 4.25313e-05, -4.61431e-04, 1.04429e-04, 0.0, 0.0),
    10: (14.077961, -2.39761e-03, -7.30547e-03, -4.77328e-04, 1.78972e-04, -2.13845e-05, -3.0345e-05),
    11: (-11.462744, -1.38475e-02, -1.69941e-03, -1.89888e-04, -1.0715e-05, 2.04281e-05, -6.69976e-07),
    12: (0.075252, -2.25431e-02, -4.19947e-03, 2.64139e-03, 1.35659e-04, -1.221e-04, 1.16307e-05),
    13: (-37.581096, -3.12228e-02, 4.01892e-03, -3.77452e-04, -3.4353e-05, 9.98866e-06, -7.29028e-07),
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
