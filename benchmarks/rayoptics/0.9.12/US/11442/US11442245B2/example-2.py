"""US11442245B2/example-2: camera lens, 9 elements, 48.54 mm, f/3.55. RayOptics 0.9.12.

Written by a program from lens.md, not by hand.
"""

import json

from rayoptics.elem.profiles import RadialPolynomial
from rayoptics.environment import FieldSpec, OpticalModel, PupilSpec, WvlSpec

WAVELENGTH = 587.5618  # nm
STOP = 4
EPD = 48.54 / 3.55

ROWS = [  # radius (0 is flat), thickness, (index, Abbe number)
    (62.547, 1.01, (1.6727, 32.1)),  # 1
    (15.881, 3.18, (1.83481, 42.74)),
    (73.497, 4.16, None),
    (0.0, 5.69, None),  # 4: stop
    (-32.001, 1.01, (1.59551, 39.24)),  # 5
    (21.113, 3.64, (1.8919, 37.13)),
    (-30.54, 1.15, None),
    (-16.24, 1.64, (1.53172, 48.84)),
    (45.122, 5.94, (1.6516, 58.55)),
    (-18.24, 0.51, None),  # 10
    (-22.499, 1.57, (1.80625, 40.91)),
    (-24.003, 4.74, None),
    (-24.421, 3.34, (1.85896, 22.73)),
    (-122.438, 5.95, None),
    (0.0, 3.94, (1.90366, 31.31)),  # 15
    (-80.306, 19.63, None),
    (0.0, 2.85, (1.5168, 64.2)),
    (0.0, 1.064985, None),
]

ASPHERES = {  # surface: K, A4, A5, ... A20
    11: (0.0, 6.7903826e-05, -1.1185017e-05, 1.0368349e-06, 4.8207757e-08, -4.7498433e-09, -3.7734309e-10, -1.7108671e-11, 2.0379508e-12, 1.8912018e-13, 5.3491724e-15, -2.1765961e-16, 1.0947969e-16, -1.5644632e-17, -3.1117477e-18, 3.7210495e-19, -7.2827709e-21, -1.82048e-22),
    12: (0.0, 9.1740432e-05, -1.4976327e-05, 1.6963876e-06, 1.1403876e-08, -5.9322374e-09, -3.7059522e-10, 8.3667279e-12, 1.9843756e-12, 2.1013188e-13, 5.2973379e-15, -8.8427059e-16, -1.6450576e-16, -5.0478708e-18, 1.1876382e-20, -1.0798695e-20, 2.722753e-20, -1.634538e-21),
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
            coefs=[0.0, 0.0, 0.0, *terms],  # starts with r^1
        )
opm.update_model()


lens = opm
out = {"f": lens["analysis_results"]["parax_data"].fod.efl}
# From surface 16, the last one with power, with the plates as thickness / index.
out["bf"] = lens["analysis_results"]["parax_data"].fod.bfl + (
    sum(t / (glass[0] if glass else 1) for _, t, glass in ROWS[15:-1])
)
print(json.dumps(out))
