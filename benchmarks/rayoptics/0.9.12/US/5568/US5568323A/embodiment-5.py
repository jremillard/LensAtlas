"""US5568323A/embodiment-5: camera lens, 14 elements, 29 mm, f/2.8. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import EvenPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 15
EPD = 29 / 2.8

ASPHERES = {  # surface: conic constant, A4, A6, A8, A10
    2: (-0.10000000000000009, 2.9616e-06, 6.2403e-10, 1.5674e-12, -2.0023e-16),
}

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (142.563, 2.0, (1.7725, 49.6)),  # 1
    (29.371, 9.9, None),
    (589.333, 2.0, (1.72916, 54.7)),
    (57.844, 0.55, None),
    (45.772, 5.12, (1.84666, 23.9)),  # 5
    (117.239, 45.91, None),
    (2292.096, 5.9, (1.7725, 49.6)),
    (-37.764, 1.5, (1.68893, 31.1)),
    (-170.564, 0.1, None),
    (37.431, 1.7, (1.80518, 25.4)),  # 10
    (24.023, 8.0, (1.48749, 70.2)),
    (114.789, 0.1, None),
    (44.002, 4.8, (1.7725, 49.6)),
    (292.417, 2.15, None),
    (0.0, 1.52, None),  # 15: stop
    (-21691.817, 3.3, (1.84666, 23.9)),
    (-41.191, 1.5, (1.7432, 49.3)),
    (66.539, 3.0, None),
    (-37.044, 1.63, (1.8061, 40.9)),
    (-67.314, 15.54, None),  # 20
    (-180.116, 5.0, (1.5924, 68.3)),
    (-27.614, 0.1, None),
    (63.29, 5.0, (1.5924, 68.3)),
    (-92.026, 2.47, None),
    (-28.946, 1.5, (1.76182, 26.5)),  # 25
    (-111.878, 39.8614, None),
]


def build():
    opm = OpticalModel()
    opm.radius_mode = True
    sm, osp = opm["seq_model"], opm["optical_spec"]
    osp["pupil"] = PupilSpec(osp, key=["object", "epd"], value=EPD)
    osp["fov"] = FieldSpec(osp, key=["object", "angle"], value=1.0, flds=[0.0, 1.0])
    osp["wvls"] = WvlSpec([(WAVELENGTH, 1.0)], ref_wl=0)
    sm.do_apertures = False
    sm.gaps[0].thi = 1e10
    for number, (radius, thickness, glass) in enumerate(ROWS, start=1):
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


lens = build()
out = {"f": first_order(lens).efl}
print(json.dumps(out))
