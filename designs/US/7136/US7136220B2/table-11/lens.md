# Lithography lens with beam splitter cube and concave mirror, 157 nm, NA 0.85, table 11

- lens: US7136220B2/table-11
- source: US7136220B2
- example: Tables 11 and 12, in text.md
- type: lithography, mirrors and lenses
- elements: 31
- surfaces: sphere, even asphere, mirror
- materials: model glass
- configurations: 1
- object: finite
- magnification: 0.251
- numerical_aperture: 0.85
- wavelength_um: 0.15763
- reading: AI

## Description

A reduction lens for wafer scanners with ultraviolet light of 157 nm, by Carl Zeiss, from the patent
"Catadioptric reduction lens". A beam splitter cube sends the light to a concave mirror and lets it
out again to a second part of lenses. A picture is made in between. All lenses are of calcium
fluoride.

## Conventions

- Lengths in mm. A radius is positive if its center of curvature is to the right.
- Thickness is the distance to the next surface along z. It is negative after an odd number of
  mirrors.
- The material column gives the index at 157.6 nm, the wavelength of the lens.
- Asphere: z = c r² / (1 + sqrt(1 - (1+K) c² r²)) + sum of A_n r^n, where c = 1/radius and r is the
  distance from the axis. K is the usual conic constant (0 is a sphere).

## System

- Object at a distance of 36 from surface 1.
- Stop: surface 49.
- Numerical aperture at the object 0.21335.
- Field: image heights up to 13.46.
- Image: surface 64, plane.

## Prescription

| surface | type | radius | thickness | material | remarks |
|---|---|---|---|---|---|
| 1 | even asphere | 500 | 20.9022623 | 1.55840983 |  |
| 2 | sphere | 942.110628 | 223.450652 | air |  |
| 3 | sphere | -899.75786 | 36.5636216 | 1.55840983 |  |
| 4 | sphere | -201.504559 | 25.8310778 | air |  |
| 5 | sphere | infinity | 80.4999994 | 1.55840983 |  |
| 6 | sphere | infinity | 80.4999994 | 1.55840983 |  |
| 7 | sphere | infinity | 20 | air |  |
| 8 | sphere | 861.89337 | 18 | 1.55840983 |  |
| 9 | sphere | 270.408127 | 252.530915 | air |  |
| 10 | sphere | -244.834973 | 17.6331217 | 1.55840983 |  |
| 11 | even asphere | -454.79723 | 30.849701 | air |  |
| 12 | sphere | -198.295615 | 17.2109705 | 1.55840983 |  |
| 13 | sphere | -615.223277 | 36.3919942 | air |  |
| 14 | sphere | -271.926611 | -36.3919942 | mirror | concave mirror |
| 15 | sphere | -615.223277 | -17.2109705 | 1.55840983 |  |
| 16 | sphere | -198.295615 | -30.849701 | air |  |
| 17 | even asphere | -454.79723 | -17.6331217 | 1.55840983 |  |
| 18 | sphere | -244.834973 | -252.530915 | air |  |
| 19 | sphere | 270.408127 | -18 | 1.55840983 |  |
| 20 | sphere | 861.89337 | -20 | air |  |
| 21 | sphere | infinity | -80.4999994 | 1.55840983 |  |
| 22 | sphere | infinity | 80.4999994 | mirror | plane mirror |
| 23 | sphere | infinity | 53.0684833 | air |  |
| 24 | sphere | 199.341566 | 30.05 | 1.55840983 |  |
| 25 | sphere | -460.337256 | 46.9346794 | air |  |
| 26 | sphere | 138.728097 | 14.7805722 | 1.55840983 |  |
| 27 | even asphere | 214.049483 | 30.3336654 | air |  |
| 28 | sphere | -228.071928 | 10.0576925 | 1.55840983 |  |
| 29 | sphere | -282.013959 | 1.05005134 | air |  |
| 30 | sphere | 130.608057 | 10.05 | 1.55840983 |  |
| 31 | even asphere | 102.384771 | 111.354418 | air |  |
| 32 | sphere | infinity | -90.341693 | mirror | plane mirror |
| 33 | sphere | -5335.50209 | -29.9910739 | 1.55840983 |  |
| 34 | even asphere | -364.00654 | -4.47984172 | air |  |
| 35 | sphere | -425.724946 | -10.1423482 | 1.55840983 |  |
| 36 | sphere | -227.015939 | -11.4682588 | air |  |
| 37 | sphere | -380.450726 | -13.4218689 | 1.55840983 |  |
| 38 | sphere | -565.293055 | -1.05212894 | air |  |
| 39 | sphere | -250.68949 | -28.7443866 | 1.55840983 |  |
| 40 | sphere | -1017.76862 | -1.38341955 | air |  |
| 41 | even asphere | -294.869745 | -10.4498071 | 1.55840983 |  |
| 42 | sphere | -305.322567 | -8.09949454 | air |  |
| 43 | sphere | -402.688007 | -33.8748199 | 1.55840983 |  |
| 44 | sphere | 846.633869 | -1.91721131 | air |  |
| 45 | even asphere | -241.9447717 | -13.295215 | 1.5584098 |  |
| 46 | sphere | -161.4522702 | -32.660698 | air |  |
| 47 | sphere | -357.7106159 | -41.590986 | 1.5584098 |  |
| 48 | sphere | 414.7495535 | 6.62988814 | air |  |
| 49 | sphere | infinity | -20.039854 | air | stop |
| 50 | sphere | -166.6967755 | -54.126055 | 1.5584098 |  |
| 51 | sphere | 3496.363023 | -3.2925264 | air |  |
| 52 | even asphere | 3595.9743 | -14.802615 | 1.5584098 |  |
| 53 | sphere | -127.853589 | -11.844124 | air |  |
| 54 | sphere | -157.0415279 | -45.397946 | 1.5584098 |  |
| 55 | sphere | 720.1763338 | -1.05 | air |  |
| 56 | sphere | -139.9326895 | -25.677157 | 1.5584098 |  |
| 57 | sphere | -298.1481689 | -4.0674706 | air |  |
| 58 | sphere | -126.0408586 | -24.656256 | 1.5584098 |  |
| 59 | sphere | -104.4531004 | -1.05 | air |  |
| 60 | even asphere | -83.2323939 | -30.05 | 1.5584098 |  |
| 61 | sphere | -613.937265 | -1.3 | air |  |
| 62 | sphere | infinity | -10 | 1.5584098 |  |
| 63 | sphere | infinity | -13.068912 | air |  |
| 64 | sphere | infinity |  |  | image |

The number in the material column is the index at 157.6 nm. A mirror sends the light back into the
material in front of it.

| surface | K | A4 | A6 | A8 | A10 | A12 | A14 |
|---|---|---|---|---|---|---|---|
| 1 | 0 | -3.2712123E-08 | -9.40293954E-13 | -6.46294158E-17 | 5.41087076E-20 | -1.45068323E-23 | 1.13364859E-27 |
| 11 | 0 | -5.14786871E-09 | -2.95669959E-15 | -2.68430622E-19 | -1.75360329E-23 | 1.64334844E-27 | -6.2274728E-32 |
| 17 | 0 | -5.14788871E-09 | -2.95669959E-15 | -2.68430622E-19 | -1.75360329E-23 | 1.64334844E-27 | -6.2274728E-32 |
| 27 | 0 | 1.1201097E-08 | 4.37694006E-12 | 1.81063824E-16 | 2.2869326E-20 | -1.22908745E-23 | 1.68652804E-27 |
| 31 | 0 | 1.21384452E-07 | 1.69072027E-12 | 7.06425492E-17 | 7.4523822E-20 | -1.55367788E-24 | -9.81276183E-28 |
| 34 | 0 | 1.15782783E-08 | -9.78005205E-13 | -7.61172073E-17 | 1.61748639E-21 | -8.49988131E-26 | 6.32925552E-30 |
| 41 | 0 | 1.68564898E-08 | -2.00899666E-13 | -3.73478444E-17 | 9.37658342E-22 | 2.2142884E-26 | -5.65946446E-31 |
| 45 | 0 | 4.62840327E-09 | -1.92324724E-13 | 1.49626921E-17 | 2.56518858E-22 | -1.69609681E-26 | 9.83578362E-31 |
| 52 | 0 | 2.17984721E-08 | -1.50220782E-12 | 1.7459701E-17 | 2.86470208E-22 | -2.13811668E-26 | 7.86460145E-31 |
| 60 | 0 | -1.03654365E-07 | -6.7610347E-12 | -1.39274121E-15 | 3.27563718E-19 | -1.31757347E-22 | -1.87623563E-27 |

## Expected results

| id | quantity | conditions | value | unit | tolerance | evidence | where |
|---|---|---|---|---|---|---|---|
| magnification | magnification |  | 0.251 |  | 0.001 | printed | text |

## Printed but not compared

- Other numbers and the curves of the plots: not read. See [text.md](../text.md) and the PDF.

## Notes

- Aperture: the patent gives the numerical aperture at the image, 0.85. The one at the object is
  calculated with the magnification.
- Field: 26 mm x 7 mm on the wafer. Half the diagonal is 13.46 mm.
- Straight drawing: the patent folds the light with a beam splitter cube and a mirror. The table is
  drawn straight, so they are plane mirror rows without the angle.
- Magnification: the text says 1/4 for all embodiments. The table gives 0.251.
- With NA 0.85 the path difference on the axis is 0.099 of a wavelength, so the table is right.
- The table was read by an AI from the text of the patent and traced before it was taken.
