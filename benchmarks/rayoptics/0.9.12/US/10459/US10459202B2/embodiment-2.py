"""US10459202B2/embodiment-2: miniature camera lens, 7 elements, 4.089 mm, f/2.05. RayOptics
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
EPD = 4.089 / 2.05
HALF_FIELD = 37.51

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.076, None),  # 1: stop
    (3.295, 0.18, (1.7174, 29.5)),
    (1.647, 0.102, None),
    (1.942, 0.635, (1.5445, 55.99)),
    (31.449, 0.03, None),  # 5
    (3.107, 0.304, (1.8211, 24.06)),
    (3.894, 0.553, None),
    (10.009, 0.452, (1.6713, 19.24)),
    (4.422, 0.351, None),
    (-9.069, 1.049, (1.5352, 56.12)),  # 10
    (-1.081, 0.02, None),
    (7.098, 0.477, (1.5352, 56.12)),
    (4.467, 0.1, None),
    (4.24, 0.395, (1.5352, 56.12)),
    (1.24, 1.154, None),  # 15
    (0.0, 0.21, (1.5168, 64.17)),
    (0.0, 0.639, None),
]

ASPHERES = {  # surface: K, A4, A6, ... A16
    2: (-1.032, -3.4327e-02, 1.6562e-03, 1.2346e-02, 2.7139e-03, -7.9043e-03, 3.3686e-03, 0.0),
    3: (-2.3364, -1.5593e-02, 1.4481e-03, 1.0375e-02, 6.0324e-03, -7.9851e-03, 2.2659e-03, 0.0),
    4: (-2.8516, -1.6564e-02, -3.8531e-02, -1.9224e-02, 1.3573e-03, 9.1603e-03, -1.7109e-02, 0.0),
    5: (0.0, -7.5891e-02, -2.2487e-02, -1.1088e-02, 3.2439e-04, 1.8525e-03, -1.6189e-03, -1.159e-03),
    6: (0.0, 7.6587e-04, 9.7374e-03, 8.375e-03, -2.362e-03, -3.0257e-05, -2.4793e-04, -2.1564e-05),
    7: (0.0, 7.8362e-03, 1.232e-02, 5.9826e-03, -1.399e-03, -3.3126e-03, 9.7793e-04, -4.8003e-04),
    8: (-17.949, -1.1108e-01, -8.9573e-03, -1.2379e-02, 7.6716e-03, 6.4451e-03, 9.8063e-04, -1.9852e-03),
    9: (7.9695, -7.4165e-02, -4.5592e-03, 4.5077e-04, -8.8776e-04, 3.7819e-04, 0.0, 0.0),
    10: (1.0682, 2.4635e-03, 1.5742e-02, -8.298e-03, -1.5198e-05, 4.3122e-04, 0.0, 0.0),
    11: (-3.0022, -6.725e-02, 1.91e-02, -2.0028e-03, 5.1946e-04, 0.0, 0.0, 0.0),
    12: (6.7634, -1.7904e-02, 2.5839e-03, 9.9502e-05, -6.3952e-05, 0.0, 0.0, 0.0),
    13: (-1.5148, -2.4751e-03, -2.8845e-04, -5.8687e-05, -1.9799e-05, 0.0, 0.0, 0.0),
    14: (-0.61767, 3.2772e-04, -2.2421e-04, -2.8527e-05, 2.4515e-06, 0.0, 0.0, 0.0),
    15: (-5.4731, -8.118e-03, 2.2836e-03, -1.7165e-04, 1.3104e-05, 0.0, 0.0, 0.0),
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
