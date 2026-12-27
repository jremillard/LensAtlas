"""US11886040B2/example-2: camera lens, 8 elements, 16.2 mm, f/1.06. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 9
EPD = 16.2 / 1.06

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (92.9472, 2.0, (1.83481, 42.7)),  # 1
    (29.4669, 10.27896, None),
    (123.44667, 3.0, (1.497, 81.5)),
    (31.81477, 34.64275, None),
    (196.66333, 16.162, (1.58313, 59.4)),  # 5
    (-49.56482, 0.5, None),
    (50.24087, 7.12352, (1.713, 53.9)),
    (896.72612, 13.31721, None),
    (0.0, 15.33339, None),  # 9: stop
    (-21.54132, 3.0, (1.95906, 17.5)),  # 10
    (81.40668, 3.0, None),
    (172.11764, 10.0, (1.801, 35)),
    (-26.16021, 0.1, None),
    (36.14047, 8.0, (1.8061, 40.9)),
    (-63.78049, 1.71479, None),  # 15
    (-65.60343, 2.0, (1.95906, 17.5)),
    (-194.83998, 15.0, None),
    (0.0, 3.6, (1.5168, 64.2)),
    (0.0, 1.24704, None),
]

ASPHERES = {  # surface: K, A3, A4, A5, A6
    14: (0.0, -1.7900418e-07, -2.2606503e-06, -9.639782e-08, 1.1971687e-09),
    15: (0.0, 1.6944014e-06, 3.0543843e-06, -2.0263464e-07, 6.9299864e-09),
}  # fmt: skip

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
        sm.ifcs[sm.cur_surface].profile = RadialPolynomial(
            r=radius,
            cc=conic,
            coefs=[0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 17, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[16:-1])
)
print(json.dumps(out))
