"""US10437010B2/embodiment-1: miniature camera lens, 7 elements, 3.864 mm, f/2.15. RayOptics
0.9.12.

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
EPD = 3.864 / 2.15
HALF_FIELD = 37.41

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, 0.12, None),  # 1: stop
    (-4.763, 0.22, (1.6613, 20.37)),
    (-5.954, 0.03, None),
    (2.042, 0.619, (1.5352, 56.09)),
    (-16.215, 0.537, None),  # 5
    (-5.7, 0.228, (1.6397, 23.53)),
    (-25.408, 0.174, None),
    (-3.464, 0.275, (1.6613, 20.37)),
    (-3.577, 0.349, None),
    (-2.336, 0.656, (1.713, 53.94)),  # 10
    (-1.061, 0.035, None),
    (18.689, 0.361, (1.882, 37.22)),
    (5.087, 0.05, None),
    (2.032, 0.34, (1.6613, 20.37)),
    (0.971, 0.917, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.5, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (0.0, -2.6523e-03, 4.4773e-02, -3.2967e-02, -6.694e-02, 7.9379e-02, 3.6369e-02, -5.0271e-02),
    3: (0.0, 5.3186e-02, -6.0307e-02, 4.1109e-02, -4.042e-03, 0.0, 0.0, 0.0),
    4: (0.36081, 4.6526e-02, -1.2724e-01, 7.9335e-02, 3.8956e-02, -9.0692e-02, 1.5259e-02, 1.8617e-02),
    5: (0.0, -5.6285e-02, 5.4842e-02, -1.8168e-01, 1.6293e-01, 4.2116e-02, -1.6963e-01, 8.4078e-02),
    6: (0.0, -1.0816e-01, 2.8893e-02, -7.0588e-02, 3.1171e-02, 2.864e-02, 4.3146e-02, -3.2464e-02),
    7: (0.0, -4.1031e-02, 2.4487e-02, -2.9198e-02, 3.6101e-03, 7.8325e-03, 3.5682e-03, 3.1824e-03),
    8: (5.9963, -2.6133e-02, 3.7005e-02, 3.797e-02, -1.3868e-02, -3.507e-03, 4.1799e-03, 0.0),
    9: (-0.41506, -7.5265e-02, 5.1869e-02, -7.2959e-03, 1.7452e-02, 4.6856e-03, -5.3386e-03, 0.0),
    10: (0.37716, -7.0115e-03, 2.3238e-02, -3.504e-03, -2.2481e-03, -7.8522e-05, 0.0, 0.0),
    11: (-3.7186, -6.6252e-02, 3.4209e-02, -4.7883e-03, 1.9548e-05, -1.9749e-04, 0.0, 0.0),
    12: (0.0, -2.0996e-02, 3.9942e-03, -8.3643e-05, -1.1349e-04, 2.7068e-05, -1.1389e-06, -9.6825e-08),
    13: (-35.737, -1.336e-02, -1.864e-03, 3.8688e-04, -1.1395e-04, 1.4624e-05, 4.2303e-08, 1.2963e-07),
    14: (-4.0703, -4.5313e-02, 4.5497e-03, -4.0769e-04, -1.0904e-05, 1.3491e-06, 3.6905e-07, 1.369e-07),
    15: (-4.6962, -3.1215e-02, 3.3334e-03, -4.3291e-05, -7.9224e-06, -3.4713e-07, -1.5487e-07, 2.5176e-08),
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
