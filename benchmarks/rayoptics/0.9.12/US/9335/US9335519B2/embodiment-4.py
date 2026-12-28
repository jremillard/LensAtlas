"""US9335519B2/embodiment-4: miniature camera lens, 6 elements, 3.413 mm, f/2.4. RayOptics 0.9.12.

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
EPD = 3.413 / 2.4
HALF_FIELD = 35.0

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (0.0, -0.06766, None),  # 1: stop
    (3.04878, 0.487318, (1.565, 58)),
    (-7.09009, 0.709991, None),
    (-1.43163, 0.3, (1.64, 23.3)),
    (-3.32912, 0.200897, None),  # 5
    (8.38244, 0.67283, (1.565, 58)),
    (-2.61902, 0.056493, None),
    (11.54583, 0.3, (1.607, 26.6)),
    (9.60829, 0.248238, None),
    (-10.4681, 0.493445, (1.565, 58)),  # 10
    (-0.9722, 0.05, None),
    (3.17256, 0.3, (1.543, 56.5)),
    (0.60603, 0.8, None),
    (0.0, 0.2, (1.517, 64.2)),
    (0.0, 0.250324, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10, A12, A14
    2: (-3.55465, -2.04744e-02, -5.346e-02, 4.02998e-02, -9.01545e-02, 0.0, 0.0),
    3: (50.0, -4.06834e-02, -4.42694e-02, 1.90593e-02, -4.06761e-02, 0.0, 0.0),
    4: (-0.068329, 1.62586e-02, -3.97672e-02, 7.47414e-03, -7.98339e-03, 0.0, 0.0),
    5: (2.812943, -1.11566e-02, -1.4304e-02, -3.64371e-03, -2.84756e-04, 0.0, 0.0),
    6: (-35.928756, -1.27474e-02, 2.68891e-04, -2.21446e-04, -5.21893e-04, 0.0, 0.0),
    7: (0.05331, 1.25566e-02, 2.02323e-03, 7.52816e-04, 1.10139e-04, 0.0, 0.0),
    8: (29.119805, -8.2854e-03, -6.60797e-04, -1.19166e-03, -1.5247e-04, 0.0, 0.0),
    9: (12.574354, -2.85222e-03, -2.54574e-03, 5.23081e-04, 2.09055e-04, -4.72916e-05, -6.20378e-06),
    10: (-40.782353, 1.67498e-02, 2.27977e-03, -1.11486e-04, 1.9818e-05, 0.0, 0.0),
    11: (-9.486269, 2.5294e-02, 5.37769e-03, 8.29631e-05, -1.66151e-04, -2.4494e-05, -1.90298e-06),
    12: (-34.69517, -6.47119e-02, 4.31205e-03, 1.5492e-05, 2.69482e-04, 5.12503e-07, -1.55201e-05),
    13: (-4.526706, -4.80206e-02, 7.52866e-03, -8.72562e-04, -6.75179e-05, 1.8416e-06, 1.85082e-06),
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
