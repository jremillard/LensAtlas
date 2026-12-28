"""US12025777B2/embodiment-3: miniature camera lens, 8 elements, 5.03 mm, f/1.76. RayOptics 0.9.12.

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
EPD = 5.03 / 1.76
HALF_FIELD = 40.5

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (-19.263, 0.562, (1.634, 23.8)),  # 1
    (-12.564, 0.3, None),
    (2.513, 0.828, (1.545, 56.1)),
    (42.625, 0.034, None),
    (0.0, 0.0, None),  # 5: stop
    (4.101, 0.25, (1.669, 19.5)),
    (2.589, 0.465, None),
    (0.0, 0.096, None),
    (17.489, 0.325, (1.66, 20.4)),
    (5.369, 0.034, None),  # 10
    (8.535, 0.736, (1.566, 37.4)),
    (-44.235, 0.351, None),
    (12.038, 0.38, (1.566, 37.4)),
    (22.18, 0.177, None),
    (1.994, 0.436, (1.544, 56)),  # 15
    (2.71, 0.878, None),
    (4.166, 0.435, (1.534, 55.9)),
    (1.677, 0.478, None),
    (0.0, 0.15, (1.517, 64.2)),
    (0.0, 0.183, None),  # 20
]

ASPHERES = {  # surface: K, A4, A6, ... A20
    1: (42.416, -2.0584e-03, 1.0208e-03, -5.5961e-05, -9.5392e-06, 2.0358e-07, 1.6629e-08, 1.1465e-08, 0.0, 0.0),
    2: (-43.492, 4.2534e-04, 3.8024e-04, 1.0166e-04, -1.5763e-05, -7.9989e-06, 1.1589e-06, 0.0, 0.0, 0.0),
    3: (0.24889, 2.8292e-03, 7.5927e-04, -2.3785e-03, 1.2685e-03, -2.2196e-04, -1.1399e-06, 0.0, 0.0, 0.0),
    4: (47.188, -1.6804e-03, -1.7038e-02, 2.2036e-02, -1.2359e-02, 3.499e-03, -4.1927e-04, 0.0, 0.0, 0.0),
    6: (-24.958, 4.0829e-02, -4.3825e-02, 4.0106e-02, -1.7841e-02, 3.6044e-03, -2.5679e-04, 0.0, 0.0, 0.0),
    7: (-2.7633, 1.5252e-02, 1.0965e-03, 1.4815e-03, 5.1784e-03, -3.8451e-03, 9.7926e-04, -5.1374e-05, 0.0, 0.0),
    9: (-80.0, -4.1986e-02, 2.2567e-02, -3.5126e-02, 2.7653e-02, -1.0057e-02, 1.4888e-03, 0.0, 0.0, 0.0),
    10: (-2.7262, -5.523e-02, 3.4286e-02, -2.7272e-02, 1.3919e-02, -3.2685e-03, 2.806e-04, 0.0, 0.0, 0.0),
    11: (-23.113, -3.6205e-02, 2.88e-02, -1.5564e-02, 5.9497e-03, -1.2467e-03, 1.1037e-04, 0.0, 0.0, 0.0),
    12: (27.903, -2.4908e-02, -5.7304e-03, 8.8065e-04, 2.3892e-03, -1.2348e-03, 1.7532e-04, 0.0, 0.0, 0.0),
    13: (17.12, 2.3506e-02, -7.035e-03, -8.9709e-03, 5.6494e-03, -1.9869e-03, 4.1377e-04, -4.0908e-05, 0.0, 0.0),
    14: (-1.0, -3.7205e-02, 5.0484e-02, -3.3817e-02, 1.0993e-02, -2.0694e-03, 2.3799e-04, -1.552e-05, 4.2449e-07, 0.0),
    15: (-6.1434, 4.7659e-03, -2.1144e-02, 7.7633e-03, -2.8057e-03, 6.0739e-04, -5.9873e-05, 2.0794e-06, 0.0, 0.0),
    16: (-1.4324, -5.862e-04, -2.3873e-02, 1.0407e-02, -3.3918e-03, 8.1637e-04, -1.3253e-04, 1.346e-05, -7.6081e-07, 1.7926e-08),
    17: (-39.479, -1.3176e-01, 5.1548e-02, -1.5596e-02, 3.0735e-03, -3.455e-04, 2.0415e-05, -5.1886e-07, 1.932e-09, 0.0),
    18: (-7.2413, -7.2164e-02, 2.7376e-02, -7.7907e-03, 1.3396e-03, -1.4173e-04, 9.788e-06, -4.7664e-07, 1.6503e-08, -3.0101e-10),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 6, 4: 9, 5: 11, 6: 13, 7: 15, 8: 17}  # number: front surface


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
