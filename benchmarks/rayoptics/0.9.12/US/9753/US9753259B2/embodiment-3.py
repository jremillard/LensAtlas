"""US9753259B2/embodiment-3: camera lens, 6 elements, 3.408 mm. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 7
EPD = 3.408 / 4  # the F-number is not given, and no result depends on it

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (66.77321, 2.232047, (1.497, 81.61)),  # 1
    (5.26359, 2.477945, None),
    (18.41423, 0.853001, (1.51633, 64.1)),
    (5.2492, 1.837199, None),
    (-104.47, 8.795838, (1.65, 21.4)),  # 5
    (66.72218, 0.058462, None),
    (0.0, 0.052067, None),  # 7: stop
    (9.30752, 2.404947, (1.497, 81.61)),
    (-8.17008, 1.512149, None),
    (5.82652, 3.07992, (1.565, 58)),  # 10
    (-18.1274, 0.554318, None),
    (-11.2323, 0.622305, (1.65, 21.4)),
    (192.2671, 1.0, None),
    (0.0, 0.85, (1.517, 64.13)),
    (0.0, 3.662281, None),  # 15
]

ASPHERES = {  # surface: K, A4, A6, A8, A10
    5: (-8.95217, -1.06346e-03, -5.48917e-05, 1.16564e-06, -1.24968e-07),
    6: (-28.897867, -2.63319e-04, 2.70072e-05, 9.2164e-08, 9.00631e-09),
    10: (-4.590841, 1.83242e-03, -1.01493e-04, 1.29923e-08, -3.13883e-08),
    11: (2.805394, -2.81557e-03, 9.02524e-05, 1.79522e-06, -1.05969e-07),
    12: (-5.647697, -1.07933e-03, 5.02717e-05, 9.97081e-06, -3.60233e-07),
    13: (19.519685, 3.1328e-03, -4.58211e-05, 2.44375e-06, -1.68579e-07),
}  # fmt: skip

ELEMENTS = {1: 1, 2: 3, 3: 5, 4: 8, 5: 10, 6: 12}  # number: front surface


def build(table, epd, first=1):
    """Surfaces of the lens from number `first` on."""
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=epd)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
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


lens = build(ROWS, EPD)
out = {"f": first_order(lens).efl}
for number, front in ELEMENTS.items():
    radius, thickness, _ = ROWS[front]  # the rear surface, with air behind it
    pair = [ROWS[front - 1], (radius, thickness, None)]
    out[f"f_element{number}"] = first_order(build(pair, 0.1, first=front)).efl
print(json.dumps(out))
